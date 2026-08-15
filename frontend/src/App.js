import React, { useState, useEffect } from 'react';
import { ThemeProvider } from '@mui/material/styles';
import theme from './theme';
import CssBaseline from '@mui/material/CssBaseline';
import GlobalStyles from '@mui/material/GlobalStyles';
import Container from '@mui/material/Container';
import Box from '@mui/material/Box';
import Typography from '@mui/material/Typography';
import Paper from '@mui/material/Paper';
import Grid from '@mui/material/Grid';
import Alert from '@mui/material/Alert';
import AlertTitle from '@mui/material/AlertTitle';
import Dns from '@mui/icons-material/Dns';
import VpnKey from '@mui/icons-material/VpnKey';
import ReportProblem from '@mui/icons-material/ReportProblem';
import { Line } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

const WS_URL = process.env.REACT_APP_WS_URL || 'ws://localhost:8000/ws';

const SEVERITY_BY_RISK = {
  high: 'error',
  medium: 'warning',
  low: 'success',
};

const severityFor = (riskLevel) =>
  SEVERITY_BY_RISK[String(riskLevel).toLowerCase()] || 'info';

// Register ChartJS components
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

function App() {
  const [logs, setLogs] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const [stats, setStats] = useState({
    totalRequests: 0,
    suspiciousActivities: 0,
    blockedIps: new Set(),
  });

  useEffect(() => {
    // Connect to WebSocket
    const ws = new WebSocket(WS_URL);
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      const isHighRisk = data.risk_level === 'High';
      
      // Update logs (keep last 50 entries)
      setLogs(prevLogs => {
        const newLogs = [data, ...prevLogs].slice(0, 50);
        return newLogs;
      });
      
      // Update stats
      setStats(prevStats => {
        const blockedIps = new Set(prevStats.blockedIps);
        if (isHighRisk) {
          blockedIps.add(data.ip);
        }
        
        return {
          totalRequests: prevStats.totalRequests + 1,
          suspiciousActivities: prevStats.suspiciousActivities + (data.is_suspicious ? 1 : 0),
          blockedIps: blockedIps,
        };
      });
      
      // Add to alerts if suspicious
      if (isHighRisk) {
        setAlerts(prevAlerts => {
          const newAlert = {
            id: Date.now(),
            timestamp: data.timestamp,
            ip: data.ip,
            message: `Suspicious activity detected from ${data.ip}`,
            riskLevel: data.risk_level,
          };
          return [newAlert, ...prevAlerts].slice(0, 20); // Keep last 20 alerts
        });
      }
    };
    
    return () => ws.close();
  }, []);

  // Prepare data for the request chart
  const requestData = {
    labels: logs.slice(0, 20).map((_, i) => i).reverse(),
    datasets: [
      {
        label: 'Request Count',
        data: logs.slice(0, 20).map(log => log.request_count).reverse(),
        borderColor: theme.palette.primary.main,
        tension: 0.1,
      },
      {
        label: 'Login Attempts',
        data: logs.slice(0, 20).map(log => log.login_attempts * 5).reverse(), // Scale for visibility
        borderColor: theme.palette.secondary.main,
        tension: 0.1,
      },
    ],
  };

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
        labels: {
          color: theme.palette.text.primary,
        },
      },
      title: {
        display: true,
        text: 'Recent Activity',
        color: theme.palette.text.primary,
      },
    },
    scales: {
      y: {
        beginAtZero: true,
        ticks: {
          color: theme.palette.text.secondary,
        },
        grid: {
          color: 'rgba(255, 255, 255, 0.1)',
        },
      },
      x: {
        ticks: {
          color: theme.palette.text.secondary,
        },
        grid: {
          color: 'rgba(255, 255, 255, 0.1)',
        },
      },
    },
  };

  return (
    <ThemeProvider theme={theme}>
      <GlobalStyles
        styles={{
          '@keyframes glow': {
            '0%': {
              boxShadow: '0 0 5px rgba(0, 245, 212, 0.4)',
            },
            '50%': {
              boxShadow: '0 0 20px rgba(0, 245, 212, 0.8)',
            },
            '100%': {
              boxShadow: '0 0 5px rgba(0, 245, 212, 0.4)',
            },
          },
          body: {
            backgroundImage: 'radial-gradient(circle, rgba(0, 245, 212, 0.1) 1px, transparent 1px)',
            backgroundSize: '25px 25px',
          },
          '*::-webkit-scrollbar': {
            width: '10px',
          },
          '*::-webkit-scrollbar-track': {
            background: '#1a1a1a',
          },
          '*::-webkit-scrollbar-thumb': {
            backgroundColor: '#00f5d4',
            borderRadius: '5px',
            border: '2px solid #1a1a1a',
          },
          '*::-webkit-scrollbar-thumb:hover': {
            backgroundColor: '#ff00ff',
          },
        }}
      />
      <CssBaseline />
      <Container maxWidth="xl" sx={{ py: 4 }}>
        <Box sx={{ mb: 4 }}>
          <Typography variant="h4" component="h1" gutterBottom>
            Cyber Shield AI Dashboard
          </Typography>
          <Typography variant="subtitle1" color="text.secondary">
            Real-time threat detection and monitoring
          </Typography>
        </Box>

        {/* Stats Cards */}
        <Grid container spacing={3} sx={{ mb: 4 }}>
          <Grid item xs={12} sm={6} md={4}>
            <Paper sx={{ p: 2, textAlign: 'center', backgroundColor: 'rgba(0, 245, 212, 0.05)', border: '1px solid #00f5d4', animation: 'glow 3s infinite' }}>
              <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 1 }}><Dns /><Typography variant="h6">Total Requests</Typography></Box>
              <Typography variant="h4" color="primary">
                {stats.totalRequests}
              </Typography>
            </Paper>
          </Grid>
          <Grid item xs={12} sm={6} md={4}>
            <Paper sx={{ p: 2, textAlign: 'center', backgroundColor: 'rgba(0, 245, 212, 0.05)', border: '1px solid #00f5d4', animation: 'glow 3s infinite' }}>
              <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 1 }}><ReportProblem /><Typography variant="h6">Suspicious Activities</Typography></Box>
              <Typography variant="h4" color="warning.main">
                {stats.suspiciousActivities}
              </Typography>
            </Paper>
          </Grid>
          <Grid item xs={12} sm={6} md={4}>
            <Paper sx={{ p: 2, textAlign: 'center', backgroundColor: 'rgba(0, 245, 212, 0.05)', border: '1px solid #00f5d4', animation: 'glow 3s infinite' }}>
              <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 1 }}><VpnKey /><Typography variant="h6">Blocked IPs</Typography></Box>
              <Typography variant="h4" color="error.main">
                {stats.blockedIps.size}
              </Typography>
            </Paper>
          </Grid>
        </Grid>

        {/* Alerts */}
        <Grid container spacing={3} sx={{ mb: 4 }}>
          <Grid item xs={12} md={8}>
            <Paper sx={{ p: 2, height: '100%', backgroundColor: 'rgba(0, 245, 212, 0.05)', border: '1px solid #00f5d4', animation: 'glow 3s infinite' }}>
              <Typography variant="h6" gutterBottom>Recent Activity Logs</Typography>
              <Box sx={{ maxHeight: 400, overflow: 'auto' }}>
                {logs.map((log, index) => (
                  <Alert
                    key={index}
                    severity={severityFor(log.risk_level)}
                    sx={{
                      mb: 1,
                      backgroundColor: log.is_suspicious ? 'rgba(255, 0, 255, 0.1)' : 'rgba(0, 255, 0, 0.1)',
                      border: `1px solid ${log.is_suspicious ? theme.palette.secondary.main : theme.palette.success.main}`,
                    }}
                    iconMapping={{
                      error: <ReportProblem />,
                    }}
                  >
                    <AlertTitle>
                      {log.is_suspicious ? 'Suspicious Activity' : 'Normal Activity'} - {log.ip}
                    </AlertTitle>
                    {new Date(log.timestamp).toLocaleString()} - {log.request_count} requests, {log.login_attempts} login attempts
                  </Alert>
                ))}
              </Box>
            </Paper>
          </Grid>
          
          <Grid item xs={12} md={4}>
            <Paper sx={{ p: 2, height: '100%', backgroundColor: 'rgba(0, 245, 212, 0.05)', border: '1px solid #00f5d4', animation: 'glow 3s infinite' }}>
              <Typography variant="h6" gutterBottom>Active Alerts</Typography>
              <Box sx={{ maxHeight: 400, overflow: 'auto' }}>
                {alerts.length === 0 ? (
                  <Alert severity="info">No active alerts</Alert>
                ) : (
                  alerts.map(alert => (
                    <Alert
                      key={alert.id}
                      severity={severityFor(alert.riskLevel)}
                      sx={{ mb: 1 }}
                    >
                      <AlertTitle>Threat Detected</AlertTitle>
                      {alert.message}
                      <Box component="div" sx={{ fontSize: '0.8em', mt: 1 }}>
                        {new Date(alert.timestamp).toLocaleString()}
                      </Box>
                    </Alert>
                  ))
                )}
              </Box>
            </Paper>
          </Grid>
        </Grid>

        {/* Charts */}
        <Grid container spacing={3}>
          <Grid item xs={12}>
            <Paper sx={{ p: 2, backgroundColor: 'rgba(0, 245, 212, 0.05)', border: '1px solid #00f5d4', animation: 'glow 3s infinite' }}>
              <Box sx={{ height: 300 }}>
                <Line data={requestData} options={chartOptions} />
              </Box>
            </Paper>
          </Grid>
        </Grid>
      </Container>
    </ThemeProvider>
  );
}

export default App;