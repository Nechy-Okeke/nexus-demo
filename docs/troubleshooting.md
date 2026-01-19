# Troubleshooting Guide

## Common Issues and Solutions

### 1. Nexus Container Won't Start

**Symptoms:**
- `docker-compose up` fails
- Port 8081 already in use

**Solutions:**
```bash
# Check if port is in use
netstat -an | find "8081"

# Kill process using port 8081 (Windows)
# Find PID and kill it

# Or change port in docker-compose.yml
ports:
  - "8082:8081"
```

### 2. Cannot Access Nexus UI

**Symptoms:**
- Browser shows connection refused
- Nexus takes too long to start

**Solutions:**
```bash
# Check container status
docker-compose ps

# View logs
docker-compose logs nexus

# Wait longer - Nexus can take 2-5 minutes to start
```

### 3. Admin Password Issues

**Symptoms:**
- Cannot login as admin
- Forgot admin password

**Solutions:**
```bash
# Get initial password
docker exec nexus cat /nexus-data/admin.password

# Reset password through UI
# Or recreate container (loses data)
docker-compose down -v
docker-compose up -d
```

### 4. Artifact Upload Fails

**Symptoms:**
- Maven deploy fails with 401/403
- Authentication errors

**Solutions:**
- Check credentials in `~/.m2/settings.xml`
- Verify user has deployment permissions in Nexus
- Check repository deployment policy (Allow redeploy)

### 5. Dependencies Not Resolving

**Symptoms:**
- Build fails with missing dependencies
- Proxy repository not working

**Solutions:**
- Check proxy repository remote URL
- Verify proxy credentials if required
- Check network connectivity to remote repositories

### 6. Python Scripts Fail

**Symptoms:**
- Connection refused
- Authentication errors

**Solutions:**
- Update NEXUS_URL, USERNAME, PASSWORD in scripts
- Install required packages: `pip install requests`
- Check if Nexus is running and accessible

### 7. CI/CD Pipeline Fails

**Symptoms:**
- GitHub Actions fail
- Maven deploy step fails

**Solutions:**
- Check repository secrets are set correctly
- Verify Nexus URL in pom.xml matches your setup
- Check Nexus user permissions

## Logs and Debugging

### Nexus Logs
```bash
# View real-time logs
docker-compose logs -f nexus

# View specific log file
docker exec nexus tail -f /nexus-data/log/nexus.log
```

### Application Logs
- Check GitHub Actions output
- Maven logs: `mvn -X deploy`

### Network Issues
```bash
# Test connectivity
curl -I http://localhost:8081

# Test with authentication
curl -u admin:password http://localhost:8081/service/rest/v1/status
```

## Performance Issues

### Slow Nexus Startup
- Allocate more memory to Docker
- Use SSD storage for volumes

### Slow Artifact Downloads
- Check network bandwidth
- Use local proxy repositories
- Enable caching

## Data Recovery

### Backup Data
```bash
# Backup volume
docker run --rm -v nexus_nexus-data:/data -v $(pwd):/backup alpine tar czf /backup/nexus-backup.tar.gz -C /data .
```

### Restore Data
```bash
# Restore volume
docker run --rm -v nexus_nexus-data:/data -v $(pwd):/backup alpine sh -c "cd /data && tar xzf /backup/nexus-backup.tar.gz"
```

## Getting Help

1. Check Nexus documentation: https://help.sonatype.com/
2. Community forums: https://community.sonatype.com/
3. GitHub issues for specific problems
4. Docker logs and system diagnostics

## Prevention Tips

- Always use persistent volumes
- Regularly backup Nexus data
- Monitor disk space and memory usage
- Keep Nexus and Docker updated
- Use proper security practices
