# Nexus Demo Setup Guide

## Prerequisites

- Docker and Docker Compose installed
- Java 11+ (for the sample app)
- Maven 3.6+ (for building the app)
- Python 3.6+ (for automation scripts)

## Phase 1: Nexus Setup

1. Start Nexus using Docker Compose:
   ```bash
   docker-compose up -d
   ```

2. Wait for Nexus to start (may take 2-3 minutes)

3. Access Nexus UI at: http://localhost:8081

4. Get the initial admin password:
   ```bash
   docker exec nexus cat /nexus-data/admin.password
   ```

5. Login with username `admin` and the password from step 4

6. Change the admin password and complete setup

## Phase 2: Repository Configuration

### Create Hosted Repository (maven-releases)

1. Go to Administration → Repositories
2. Create repository → maven2 (hosted)
3. Name: `maven-releases`
4. Deployment policy: `Allow redeploy`

### Create Proxy Repository (maven-central-proxy)

1. Create repository → maven2 (proxy)
2. Name: `maven-central-proxy`
3. Remote storage: `https://repo1.maven.org/maven2/`

### Create Group Repository (maven-public)

1. Create repository → maven2 (group)
2. Name: `maven-public`
3. Add members: `maven-releases` and `maven-central-proxy`

## Phase 3: Security Configuration

### Create CI Service Account

1. Go to Security → Users
2. Create user: `ci-user`
3. Assign role: `nx-admin` (or create custom role with deploy permissions)

### Create Developer Role

1. Go to Security → Roles
2. Create role: `developer-role`
3. Add privileges: repository read access

## Phase 4: CI/CD Integration

### GitHub Actions Setup

1. Go to your repository settings → Secrets
2. Add secrets:
   - `NEXUS_USERNAME`: ci-user
   - `NEXUS_PASSWORD`: password for ci-user

### Maven Settings

Create `~/.m2/settings.xml`:

```xml
<settings>
  <servers>
    <server>
      <id>nexus</id>
      <username>ci-user</username>
      <password>your-password</password>
    </server>
  </servers>
</settings>
```

## Phase 5: Testing the Setup

1. Run the CI pipeline by pushing to main branch
2. Check Nexus UI for uploaded artifacts
3. Run automation scripts:
   ```bash
   python scripts/list_repositories.py
   python scripts/check_artifact.py
   ```

## Troubleshooting

### Common Issues

1. **Nexus not starting**: Check Docker logs with `docker-compose logs nexus`

2. **Artifact upload fails**: Verify credentials and repository permissions

3. **Dependencies not resolving**: Check proxy repository configuration

4. **Port conflicts**: Ensure port 8081 is available

### Logs Location

- Nexus logs: `docker exec nexus tail -f /nexus-data/log/nexus.log`
- Application logs: Check GitHub Actions output

## Next Steps

1. Explore Nexus UI and features
2. Try different repository types (npm, docker, etc.)
3. Implement more automation scripts
4. Set up monitoring and alerts
