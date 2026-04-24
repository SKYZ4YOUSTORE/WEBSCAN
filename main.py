#!/usr/bin/env python3
# XoraZCore WebScanner - Extreme Edition
# Created for radit | ZCoreQuantum Labs 8050

import requests
import hashlib
import sys
import threading
from urllib.parse import urljoin, urlparse, parse_qs
from bs4 import BeautifulSoup
import time

# ============ KONFIGURASI ============
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
RESET = '\033[0m'

# ============ PAYLOAD DICT ============
ADMIN_PAYLOADS = [
    "/admin", "/administrator", "/admin.php", "/admin/", "/administrator/",
    "/admin/login", "/adminpanel", "/adm", "/wp-admin", "/admincp",
    "/moderator", "/webadmin", "/admin123", "/administrator/login",
    "/admin_area", "/panel", "/dashboard", "/controlpanel", "/cpanel",
    "/admin/index.php", "/admin/login.php", "/admin/dashboard.php",
    "/administrator/index.php", "/wp-login.php", "/login/admin",
    "/user/admin", "/admins", "/admin/home", "/admin/panel", "/admincp/",
    "/admin/controlpanel", "/siteadmin", "/admin1", "/admin2", "/admin3",
    "/administrator/panel", "/admin_area/index.php", "/admin_area/login.php",
    "/admin_login", "/adminlogin", "/admin-panel", "/administrator-panel",
    "/webadmin/", "/administer", "/admin/index.html", "/admin/home.php",
    "/admin/main.php", "/masteradmin", "/superadmin", "/rootadmin",
    "/sysadmin", "/admin/backup", "/admin/config", "/admin/settings",
    "/admin/user", "/admin/users", "/admin/logs", "/admin/reports",
    "/manager", "/management", "/operator", "/system/administrator",
    "/site/administrator", "/administrator/index", "/cp", "/cpanel/",
    "/secureadmin", "/adminSecure", "/adminzone", "/backend", "/backend/",
    "/webadmin/index.php", "/adminarea", "/adminPage", "/adminsite",
    "/admin/db", "/admin/phpmyadmin", "/admin/mysql", "/admin/backups",
    "/admin/config.php", "/admin/settings.php", "/admin/logs.php", 
"/admin-area", "/admin_area", "/adminarea", "/admin_zone", "/adminzone", "/admin_hub", "/adminhub",
"/admin_center", "/admincenter", "/admin_dash", "/admindash", "/admin_portal", "/adminportal",
"/admin_gate", "/admingate", "/admin_console", "/adminconsole", "/admin_suite", "/adminsuite",
"/admin_base", "/adminbase", "/admin_node", "/adminnode", "/admin_cluster", "/admincluster",
"/admin-master", "/adminmaster", "/admin-primary", "/adminprimary", "/admin-secondary", "/adminsecondary",
"/admin-backup", "/adminbackup", "/admin-failover", "/adminfailover", "/admin-dr", "/admindr",
"/secure-admin", "/secureadmin", "/private-admin", "/privateadmin", "/restricted-admin", "/restrictedadmin",
"/protected-admin", "/protectedadmin", "/internal-admin", "/internaladmin", "/corp-admin", "/corpadmin",
"/enterprise-admin", "/enterpriseadmin", "/business-admin", "/businessadmin", "/company-admin", "/companyadmin",
"/site-admin", "/siteadmin", "/portal-admin", "/portaladmin", "/my-admin", "/myadmin", "/your-admin", "/youradmin",
"/admin-web", "/adminweb", "/admin-net", "/adminnet", "/admin-cloud", "/admincloud", "/admin-db", "/admindb",
"/admin-app", "/adminapp", "/admin-sys", "/adminsys", "/admin-it", "/adminit", "/admin-sec", "/adminsec",
"/admin001", "/admin002", "/admin003", "/admin004", "/admin005", "/admin006", "/admin007", "/admin008", "/admin009", "/admin010",
"/admin011", "/admin012", "/admin013", "/admin014", "/admin015", "/admin016", "/admin017", "/admin018", "/admin019", "/admin020",
"/admin021", "/admin022", "/admin023", "/admin024", "/admin025", "/admin026", "/admin027", "/admin028", "/admin029", "/admin030",
"/admin031", "/admin032", "/admin033", "/admin034", "/admin035", "/admin036", "/admin037", "/admin038", "/admin039", "/admin040",
"/admin041", "/admin042", "/admin043", "/admin044", "/admin045", "/admin046", "/admin047", "/admin048", "/admin049", "/admin050",
"/admin051", "/admin052", "/admin053", "/admin054", "/admin055", "/admin056", "/admin057", "/admin058", "/admin059", "/admin060",
"/admin061", "/admin062", "/admin063", "/admin064", "/admin065", "/admin066", "/admin067", "/admin068", "/admin069", "/admin070",
"/admin071", "/admin072", "/admin073", "/admin074", "/admin075", "/admin076", "/admin077", "/admin078", "/admin079", "/admin080",
"/admin081", "/admin082", "/admin083", "/admin084", "/admin085", "/admin086", "/admin087", "/admin088", "/admin089", "/admin090",
"/admin091", "/admin092", "/admin093", "/admin094", "/admin095", "/admin096", "/admin097", "/admin098", "/admin099", "/admin100",
"/adm1", "/adm2", "/adm3", "/adm4", "/adm5", "/adm6", "/adm7", "/adm8", "/adm9", "/adm10",
"/adm11", "/adm12", "/adm13", "/adm14", "/adm15", "/adm16", "/adm17", "/adm18", "/adm19", "/adm20",
"/administrator1", "/administrator2", "/administrator3", "/administrator4", "/administrator5",
"/administrator6", "/administrator7", "/administrator8", "/administrator9", "/administrator10",
"/administrator11", "/administrator12", "/administrator13", "/administrator14", "/administrator15",
"/webadmin1", "/webadmin2", "/webadmin3", "/webadmin4", "/webadmin5", "/webadmin6", "/webadmin7", "/webadmin8", "/webadmin9", "/webadmin10",
"/sysadmin1", "/sysadmin2", "/sysadmin3", "/sysadmin4", "/sysadmin5", "/sysadmin6", "/sysadmin7", "/sysadmin8", "/sysadmin9", "/sysadmin10",
"/itadmin1", "/itadmin2", "/itadmin3", "/itadmin4", "/itadmin5", "/itadmin6", "/itadmin7", "/itadmin8", "/itadmin9", "/itadmin10",
"/secadmin1", "/secadmin2", "/secadmin3", "/secadmin4", "/secadmin5", "/secadmin6", "/secadmin7", "/secadmin8", "/secadmin9", "/secadmin10",
"/dbadmin1", "/dbadmin2", "/dbadmin3", "/dbadmin4", "/dbadmin5", "/dbadmin6", "/dbadmin7", "/dbadmin8", "/dbadmin9", "/dbadmin10",
"/cloudadmin1", "/cloudadmin2", "/cloudadmin3", "/cloudadmin4", "/cloudadmin5", "/cloudadmin6", "/cloudadmin7", "/cloudadmin8", "/cloudadmin9", "/cloudadmin10",
"/appadmin1", "/appadmin2", "/appadmin3", "/appadmin4", "/appadmin5", "/appadmin6", "/appadmin7", "/appadmin8", "/appadmin9", "/appadmin10",
"/netadmin1", "/netadmin2", "/netadmin3", "/netadmin4", "/netadmin5", "/netadmin6", "/netadmin7", "/netadmin8", "/netadmin9", "/netadmin10",
"/masteradmin1", "/masteradmin2", "/masteradmin3", "/masteradmin4", "/masteradmin5",
"/superadmin1", "/superadmin2", "/superadmin3", "/superadmin4", "/superadmin5",
"/rootadmin1", "/rootadmin2", "/rootadmin3", "/rootadmin4", "/rootadmin5",
"/globaladmin1", "/globaladmin2", "/globaladmin3", "/globaladmin4", "/globaladmin5",
"/headadmin1", "/headadmin2", "/headadmin3", "/headadmin4", "/headadmin5",
"/leadadmin1", "/leadadmin2", "/leadadmin3", "/leadadmin4", "/leadadmin5",
"/coreadmin1", "/coreadmin2", "/coreadmin3", "/coreadmin4", "/coreadmin5",
"/primeadmin1", "/primeadmin2", "/primeadmin3", "/primeadmin4", "/primeadmin5",
"/eliteadmin1", "/eliteadmin2", "/eliteadmin3", "/eliteadmin4", "/eliteadmin5",
"/admin-panel01", "/admin-panel02", "/admin-panel03", "/admin-panel04", "/admin-panel05",
"/admin-cp01", "/admin-cp02", "/admin-cp03", "/admin-cp04", "/admin-cp05",
"/admin-console01", "/admin-console02", "/admin-console03", "/admin-console04", "/admin-console05",
"/admin-dashboard01", "/admin-dashboard02", "/admin-dashboard03", "/admin-dashboard04", "/admin-dashboard05", "/admin-panel", "/admin-cp", "/admin-console", "/admin-dashboard", "/admin-portal", "/admin-gateway",
"/admin-gui", "/admin-ui", "/admin-interface", "/admin-frontend", "/admin-backend", "/admin-api",
"/admin-rest", "/admin-graphql", "/admin-websocket", "/admin-rpc", "/admin-grpc", "/admin-soap",
"/admin-json", "/admin-xml", "/admin-ajax", "/admin-upload", "/admin-download", "/admin-export",
"/admin-import", "/admin-sync", "/admin-migrate", "/admin-deploy", "/admin-release", "/admin-build",
"/admin-compile", "/admin-package", "/admin-bundle", "/admin-asset", "/admin-static", "/admin-media",
"/admin-cache", "/admin-session", "/admin-token", "/admin-oauth", "/admin-sso", "/admin-ldap",
"/admin-radius", "/admin-saml", "/admin-openid", "/admin-jwt", "/admin-api-key", "/admin-webhook",
"/admin-cron", "/admin-scheduler", "/admin-worker", "/admin-queue", "/admin-job", "/admin-task",
"/admin-log", "/admin-logs", "/admin-audit", "/admin-trace", "/admin-monitor", "/admin-metrics",
"/admin-health", "/admin-status", "/admin-ping", "/admin-ready", "/admin-live", "/admin-probe",
"/admin-diagnostic", "/admin-debug", "/admin-troubleshoot", "/admin-maintenance", "/admin-upgrade",
"/admin-patch", "/admin-hotfix", "/admin-rollback", "/admin-restore", "/admin-recovery",
"/admin-disaster", "/admin-failover2", "/admin-replica", "/admin-cluster2", "/admin-node",
"/admin-instance", "/admin-tenant", "/admin-organization", "/admin-org", "/admin-team",
"/admin-member", "/admin-user", "/admin-users", "/admin-profile", "/admin-account", "/admin-setting",
"/admin-settings", "/admin-config", "/admin-configuration", "/admin-option", "/admin-preference",
"/admin-role", "/admin-roles", "/admin-permission", "/admin-rights", "/admin-acl",
"/admin-policy", "/admin-rule", "/admin-workflow", "/admin-process", "/admin-approval",
"/admin-request", "/admin-ticket", "/admin-support", "/admin-help", "/admin-faq",
"/admin-guide", "/admin-manual", "/admin-doc", "/admin-docs", "/admin-documentation",
"/admin-knowledge", "/admin-knowledgebase", "/admin-wiki", "/admin-tutorial", "/admin-onboarding",
"/admin-welcome", "/admin-start", "/admin-begin", "/admin-quickstart", "/admin-getting-started",
"/admin-tools", "/admin-utility", "/admin-util", "/admin-helper", "/admin-assistant",
"/admin-bot", "/admin-chat", "/admin-message", "/admin-notification", "/admin-alert",
"/admin-warning", "/admin-error", "/admin-critical", "/admin-emergency", "/admin-incident",
"/admin-problem", "/admin-issue", "/admin-bug", "/admin-fix", "/admin-resolution",
"/admin-workaround", "/admin-patch2", "/admin-update", "/admin-version", "/admin-version2",
"/admin-v1", "/admin-v2", "/admin-v3", "/admin-v4", "/admin-v5", "/admin-v6", "/admin-v7", "/admin-v8", "/admin-v9", "/admin-v10",
"/admin-legacy", "/admin-old", "/admin-classic", "/admin-original", "/admin-archive",
"/admin-deprecated", "/admin-retired", "/admin-discontinued", "/admin-obsolete", "/admin-eol",
"/admin-current", "/admin-new", "/admin-modern", "/admin-latest", "/admin-stable",
"/admin-beta", "/admin-alpha", "/admin-dev2", "/admin-test2", "/admin-qa", "/admin-uat",
"/admin-preview", "/admin-demo", "/admin-sandbox", "/admin-staging2", "/admin-integration",
"/admin-production", "/admin-prod2", "/admin-live2", "/admin-master", "/admin-slave"
]

SUBDO_PAYLOADS = [
    "admin", "mail", "ftp", "webmail", "support", "dev", "test", "staging",
    "api", "cdn", "static", "images", "img", "video", "assets", "res",
    "download", "files", "upload", "docs", "documentation", "wiki",
    "blog", "news", "forum", "community", "shop", "store", "cart",
    "payment", "secure", "security", "ssl", "vpn", "remote", "ssh",
    "database", "db", "sql", "mysql", "pgsql", "redis", "mongo", "elastic",
    "backup", "backups", "archive", "old", "new", "beta", "alpha", "dev2",
    "test2", "sandbox", "demo", "stage", "prod", "production", "live",
    "app", "apps", "mobile", "m", "api2", "rest", "graphql", "socket",
    "stream", "live", "edge", "stats", "analytics", "tracking", "metrics",
    "monitor", "monitoring", "status", "health", "healthcheck", "ping",
    "dashboard", "reports", "report", "insights", "logs", "log", "debug",
    "devops", "ci", "jenkins", "gitlab", "github", "bitbucket", "jira",
    "confluence", "slack", "discord", "chat", "irc", "xmpp", "email",
    "smtp", "pop3", "imap", "calendar", "drive", "cloud", "storage",
    "backup2", "cdn2", "static2", "assets2", "media", "mediaserver",
    "streaming", "vod", "livevideo", "rtmp", "webrtc", "signal", "webhook",
    "gateway", "router", "proxy", "cache", "memcache", "redis2", "kafka",
    "rabbitmq", "queue", "worker", "job", "cron", "scheduler", "task",
    "event", "notification", "alert", "alerts", "incident", "emergency", "www", "mail", "ftp", "localhost", "webmail", "smtp", "pop", "ns1", "webdisk", "ns2",
    "cpanel", "whm", "autodiscover", "autoconfig", "ns3", "m", "imap", "test", "ns",
    "blog", "pop3", "dev", "www2", "admin", "forum", "news", "vpn", "ns4", "mail2",
    "new", "mysql", "old", "lists", "support", "mobile", "mx", "static", "docs",
    "beta", "shop", "sql", "secure", "demo", "cp", "calendar", "wiki", "web", "media",
    "email", "images", "img", "download", "dns", "piwik", "stats", "dashboard", "portal",
    "manage", "start", "info", "apps", "video", "sip", "dns2", "api", "cdn", "mssql",
    "remote", "server", "ftp2", "stage", "vps", "monitor", "help", "orange", "live",
    "search", "client", "cloud", "partner", "mob", "store", "bbs", "register", "auth",
    "pay", "payment", "members", "my", "webapp", "app", "internal", "tools", "backup",
    "db", "data", "files", "upload", "downloads", "cache", "proxy", "ftp1", "mx1",
    "mx2", "smtp2", "mail1", "dns1", "mail3", "pop2", "imap2", "imap1", "smtp1", "admin", "administrator", "adm", "admin1", "admin2", "admin3", "admin4", "admin5", "administrator1", "administrator2",
    "cp", "cpanel", "control", "controlpanel", "dashboard", "manage", "manager", "management", "sysadmin", "webadmin",
    "siteadmin", "superadmin", "rootadmin", "masteradmin", "globaladmin", "mainadmin", "headadmin", "senioradmin", "junioradmin", "adminpanel",
    "admins", "administrators", "adminarea", "adminzone", "adminhub", "admincenter", "admindash", "adminportal", "admingate", "adminconsole",
    "a", "ad", "adm1", "adm2", "adm3", "adm4", "adm5", "administrate", "administrative", "administration",
    
    # Panel hosting (40)
    "whm", "webhost", "hosting", "server", "vps", "dedicated", "hostmanager", "reseller", "resellerpanel", "webcp",
    "directadmin", "vestacp", "cyberpanel", "virtualmin", "webmin", "usermin", "ispconfig", "zpanel", "sentora", "ajenti",
    "kloxo", "interworx", "pterodactyl", "hestiacp", "froxlor", "aaPanel", "fastpanel", "centoswebpanel", "webuzo", "cwp",
    
    # Login/auth (40)
    "login", "signin", "logon", "auth", "authenticate", "loginpanel", "signinpanel", "authpanel", "securelogin", "securesignin",
    "member", "members", "memberlogin", "memberarea", "memberzone", "user", "users", "userpanel", "userarea", "userzone",
    "portal", "myportal", "clientportal", "customerportal", "userportal", "memberportal", "adminportal", "secureportal", "access", "gateway",
    
    # Enterprise (50)
    "corporate", "enterprise", "business", "company", "intranet", "extranet", "hr", "humanresources", "payroll", "finance",
    "accounting", "billing", "invoicing", "erp", "crm", "sales", "marketing", "support", "helpdesk", "servicedesk",
    "it", "itsupport", "help", "service", "operations", "devops", "engineering", "research", "development", "staging",
    
    # Security (40)
    "secure", "security", "safe", "protected", "restricted", "private", "confidential", "secret", "classified", "vault",
    "gatekeeper", "firewall", "proxy", "vpn", "gateway", "bastion", "jump", "jumphost", "pam", "privileged",
    
    # Monitoring (30)
    "monitor", "monitoring", "observability", "metrics", "stats", "statistics", "grafana", "prometheus", "nagios", "zabbix",
    "checkmk", "datadog", "newrelic", "dynatrace", "appdynamics", "splunk", "elastic", "kibana", "logstash", "fluentd",
    
    # Database (30)
    "db", "database", "sql", "mysql", "postgres", "postgresql", "mongodb", "redis", "couchdb", "mariadb",
    "oracle", "mssql", "sqlserver", "dba", "dbadmin", "phpmyadmin", "adminer", "pgadmin", "mongoadmin", "rediscommander",
    
    # Development (40)
    "dev", "development", "staging", "stage", "test", "testing", "qa", "quality", "uat", "preprod",
    "sandbox", "demo", "prototype", "beta", "alpha", "nightly", "release", "build", "ci", "cd",
    "jenkins", "gitlab", "github", "bitbucket", "jira", "confluence", "sonarqube", "artifactory", "nexus", "docker",
    
    # Cloud & Infrastructure (50)
    "cloud", "aws", "azure", "gcp", "googlecloud", "amazon", "digitalocean", "linode", "vultr", "heroku",
    "k8s", "kubernetes", "docker", "container", "orchestration", "terraform", "ansible", "puppet", "chef", "salt",
    "openstack", "vmware", "vcenter", "esxi", "hyperv", "xen", "kvm", "proxmox", "ovirt", "libvirt",
    
    # Backup & Storage (30)
    "backup", "backups", "backup01", "backup02", "storage", "filestorage", "blockstorage", "objectstorage", "nas", "san",
    "archive", "archival", "snapshot", "snapshots", "restore", "disaster", "recovery", "dr", "failover", "replica",
    
    # Network (40)
    "network", "net", "switch", "router", "firewall", "loadbalancer", "lb", "haproxy", "nginx", "apache",
    "traefik", "istio", "envoy", "dns", "nameserver", "ns", "dhcp", "ntp", "radius", "tacacs",
    "snmp", "syslog", "netflow", "sflow", "ipam", "netbox", "phpipam", "observium", "librenms", "cacti",
    
    # Communication (30)
    "mail", "email", "smtp", "imap", "pop3", "exchange", "outlook", "zimbra", "roundcube", "squirrelmail",
    "chat", "xmpp", "jabber", "mattermost", "rocket", "slack", "discord", "teams", "zoom", "meet",
    
    # IoT & Special (40)
    "iot", "device", "devices", "sensor", "sensors", "gateway", "edge", "fog", "smart", "connected",
    "api", "rest", "graphql", "websocket", "mqtt", "coap", "amqp", "kafka", "rabbitmq", "activemq",
    
    # Logging (20)
    "log", "logs", "logging", "audit", "auditing", "forensics", "forensic", "investigation", "trace", "tracing",
    
    # Numbered variants (250)
    "admin01", "admin02", "admin03", "admin04", "admin05", "admin06", "admin07", "admin08", "admin09", "admin10",
    "admin11", "admin12", "admin13", "admin14", "admin15", "admin16", "admin17", "admin18", "admin19", "admin20",
    "admin21", "admin22", "admin23", "admin24", "admin25", "admin26", "admin27", "admin28", "admin29", "admin30",
    "admin31", "admin32", "admin33", "admin34", "admin35", "admin36", "admin37", "admin38", "admin39", "admin40",
    "admin41", "admin42", "admin43", "admin44", "admin45", "admin46", "admin47", "admin48", "admin49", "admin50",
    "adm01", "adm02", "adm03", "adm04", "adm05", "adm06", "adm07", "adm08", "adm09", "adm10",
    "adm11", "adm12", "adm13", "adm14", "adm15", "adm16", "adm17", "adm18", "adm19", "adm20",
    "cp01", "cp02", "cp03", "cp04", "cp05", "cp06", "cp07", "cp08", "cp09", "cp10",
    "dashboard01", "dashboard02", "dashboard03", "dashboard04", "dashboard05", "dashboard06", "dashboard07", "dashboard08", "dashboard09", "dashboard10",
    "control01", "control02", "control03", "control04", "control05", "control06", "control07", "control08", "control09", "control10",
    
    # Prefix variants (200)
    "admin-prod", "admin-dev", "admin-test", "admin-staging", "admin-live", "admin-prod01", "admin-dev01", "admin-test01", "admin-staging01", "admin-live01",
    "admin-us", "admin-eu", "admin-asia", "admin-apac", "admin-emea", "admin-na", "admin-sa", "admin-africa", "admin-anz", "admin-india",
    "admin-east", "admin-west", "admin-north", "admin-south", "admin-central", "admin-primary", "admin-secondary", "admin-backup", "admin-failover", "admin-dr",
    "secure-admin", "secure-adm", "secure-cp", "secure-dashboard", "secure-portal", "secure-gateway", "secure-access", "secure-login", "secure-auth", "secure-panel",
    "private-admin", "private-adm", "private-cp", "private-dashboard", "private-portal", "private-gateway", "private-access", "private-login", "private-auth", "private-panel",
    
    # Random combinations (100)
    "myadmin", "youradmin", "webadmin", "netadmin", "cloudadmin", "dbadmin", "appadmin", "sysadmin", "itadmin", "secadmin",
    "adminpanel", "adminconsole", "admincenter", "adminhub", "adminzone", "adminarea", "admindash", "adminportal", "admingate", "adminsuite",
    "mastercontrol", "masterpanel", "masterconsole", "masterdash", "masterportal", "mastergate", "mastersuite", "masterhub", "masterzone", "masterarea",
    "supercontrol", "superpanel", "superconsole", "superdash", "superportal", "supergate", "supersuite", "superhub", "superzone", "superarea",
    
    # More numbered (sisa hingga 1030)
    "vadmin01", "vadmin02", "vadmin03", "vadmin04", "vadmin05", "vadmin06", "vadmin07", "vadmin08", "vadmin09", "vadmin10",
    "wadmin01", "wadmin02", "wadmin03", "wadmin04", "wadmin05", "wadmin06", "wadmin07", "wadmin08", "wadmin09", "wadmin10",
    "xadmin01", "xadmin02", "xadmin03", "xadmin04", "xadmin05", "xadmin06", "xadmin07", "xadmin08", "xadmin09", "xadmin10",
    "yadmin01", "yadmin02", "yadmin03", "yadmin04", "yadmin05", "yadmin06", "yadmin07", "yadmin08", "yadmin09", "yadmin10",
    "zadmin01", "zadmin02", "zadmin03", "zadmin04", "zadmin05", "zadmin06", "zadmin07", "zadmin08", "zadmin09", "zadmin10",
    # 300 tambahan subdomain admin (batch 2)
"admin001", "admin002", "admin003", "admin004", "admin005", "admin006", "admin007", "admin008", "admin009", "admin010",
"admin011", "admin012", "admin013", "admin014", "admin015", "admin016", "admin017", "admin018", "admin019", "admin020",
"admin021", "admin022", "admin023", "admin024", "admin025", "admin026", "admin027", "admin028", "admin029", "admin030",
"admin031", "admin032", "admin033", "admin034", "admin035", "admin036", "admin037", "admin038", "admin039", "admin040",
"admin041", "admin042", "admin043", "admin044", "admin045", "admin046", "admin047", "admin048", "admin049", "admin050",
"admin051", "admin052", "admin053", "admin054", "admin055", "admin056", "admin057", "admin058", "admin059", "admin060",
"admin061", "admin062", "admin063", "admin064", "admin065", "admin066", "admin067", "admin068", "admin069", "admin070",
"admin071", "admin072", "admin073", "admin074", "admin075", "admin076", "admin077", "admin078", "admin079", "admin080",
"admin081", "admin082", "admin083", "admin084", "admin085", "admin086", "admin087", "admin088", "admin089", "admin090",
"admin091", "admin092", "admin093", "admin094", "admin095", "admin096", "admin097", "admin098", "admin099", "admin100",
"adm001", "adm002", "adm003", "adm004", "adm005", "adm006", "adm007", "adm008", "adm009", "adm010",
"adm011", "adm012", "adm013", "adm014", "adm015", "adm016", "adm017", "adm018", "adm019", "adm020",
"adm021", "adm022", "adm023", "adm024", "adm025", "adm026", "adm027", "adm028", "adm029", "adm030",
"administrator001", "administrator002", "administrator003", "administrator004", "administrator005",
"administrator006", "administrator007", "administrator008", "administrator009", "administrator010",
"administrator011", "administrator012", "administrator013", "administrator014", "administrator015",
"webadmin01", "webadmin02", "webadmin03", "webadmin04", "webadmin05", "webadmin06", "webadmin07", "webadmin08", "webadmin09", "webadmin10",
"sysadmin01", "sysadmin02", "sysadmin03", "sysadmin04", "sysadmin05", "sysadmin06", "sysadmin07", "sysadmin08", "sysadmin09", "sysadmin10",
"itadmin01", "itadmin02", "itadmin03", "itadmin04", "itadmin05", "itadmin06", "itadmin07", "itadmin08", "itadmin09", "itadmin10",
"secadmin01", "secadmin02", "secadmin03", "secadmin04", "secadmin05", "secadmin06", "secadmin07", "secadmin08", "secadmin09", "secadmin10",
"dbadmin01", "dbadmin02", "dbadmin03", "dbadmin04", "dbadmin05", "dbadmin06", "dbadmin07", "dbadmin08", "dbadmin09", "dbadmin10",
"cloudadmin01", "cloudadmin02", "cloudadmin03", "cloudadmin04", "cloudadmin05", "cloudadmin06", "cloudadmin07", "cloudadmin08", "cloudadmin09", "cloudadmin10",
"appadmin01", "appadmin02", "appadmin03", "appadmin04", "appadmin05", "appadmin06", "appadmin07", "appadmin08", "appadmin09", "appadmin10",
"netadmin01", "netadmin02", "netadmin03", "netadmin04", "netadmin05", "netadmin06", "netadmin07", "netadmin08", "netadmin09", "netadmin10",
"masteradmin001", "masteradmin002", "masteradmin003", "masteradmin004", "masteradmin005",
"superadmin001", "superadmin002", "superadmin003", "superadmin004", "superadmin005",
"rootadmin001", "rootadmin002", "rootadmin003", "rootadmin004", "rootadmin005",
"globaladmin001", "globaladmin002", "globaladmin003", "globaladmin004", "globaladmin005",
"headadmin001", "headadmin002", "headadmin003", "headadmin004", "headadmin005",
"leadadmin001", "leadadmin002", "leadadmin003", "leadadmin004", "leadadmin005",
"coreadmin001", "coreadmin002", "coreadmin003", "coreadmin004", "coreadmin005",
"primeadmin001", "primeadmin002", "primeadmin003", "primeadmin004", "primeadmin005",
"eliteadmin001", "eliteadmin002", "eliteadmin003", "eliteadmin004", "eliteadmin005",
"adminprod001", "adminprod002", "adminprod003", "adminprod004", "adminprod005",
"admintest001", "admintest002", "admintest003", "admintest004", "admintest005",
"admindev001", "admindev002", "admindev003", "admindev004", "admindev005",
"adminstage001", "adminstage002", "adminstage003", "adminstage004", "adminstage005",
"adminlive001", "adminlive002", "adminlive003", "adminlive004", "adminlive005",
"adminbeta001", "adminbeta002", "adminbeta003", "adminbeta004", "adminbeta005",
"adminalpha001", "adminalpha002", "adminalpha003", "adminalpha004", "adminalpha005",
"adminbackup001", "adminbackup002", "adminbackup003", "adminbackup004", "adminbackup005",
"adminprimary001", "adminprimary002", "adminprimary003", "adminprimary004", "adminprimary005",
"adminsecondary001", "adminsecondary002", "adminsecondary003", "adminsecondary004", "adminsecondary005",
"adminfailover001", "adminfailover002", "adminfailover003", "adminfailover004", "adminfailover005",
"admindr001", "admindr002", "admindr003", "admindr004", "admindr005",
"internaladmin01", "internaladmin02", "internaladmin03", "internaladmin04", "internaladmin05",
"corpadmin01", "corpadmin02", "corpadmin03", "corpadmin04", "corpadmin05",
"enterpriseadmin01", "enterpriseadmin02", "enterpriseadmin03", "enterpriseadmin04", "enterpriseadmin05",
"businessadmin01", "businessadmin02", "businessadmin03", "businessadmin04", "businessadmin05",
"admin", "adm", "administrator", "adminpanel", "admincp", "cp", "controlpanel",
"webadmin", "sysadmin", "itadmin", "secadmin", "dbadmin", "cloudadmin",
"appadmin", "netadmin", "masteradmin", "superadmin", "rootadmin", "globaladmin",
"mainadmin", "headadmin", "senioradmin", "junioradmin", "leadadmin", "staffadmin",
"coreadmin", "primeadmin", "eliteadmin", "ultraadmin", "megadmin", "hyperadmin",
"admin01", "admin02", "admin03", "admin04", "admin05", "admin06", "admin07", "admin08", "admin09", "admin10",
"admin11", "admin12", "admin13", "admin14", "admin15", "admin16", "admin17", "admin18", "admin19", "admin20",
"admin21", "admin22", "admin23", "admin24", "admin25", "admin26", "admin27", "admin28", "admin29", "admin30",
"admin31", "admin32", "admin33", "admin34", "admin35", "admin36", "admin37", "admin38", "admin39", "admin40",
"admin41", "admin42", "admin43", "admin44", "admin45", "admin46", "admin47", "admin48", "admin49", "admin50",
"adm01", "adm02", "adm03", "adm04", "adm05", "adm06", "adm07", "adm08", "adm09", "adm10",
"adm11", "adm12", "adm13", "adm14", "adm15", "adm16", "adm17", "adm18", "adm19", "adm20",
"administrator01", "administrator02", "administrator03", "administrator04", "administrator05",
"administrator06", "administrator07", "administrator08", "administrator09", "administrator10",
"adminprod", "admintest", "admindev", "adminstage", "adminlive", "adminbeta", "adminalpha",
"adminbackup", "adminprimary", "adminsecondary", "adminfailover", "admindr", "adminlocal",
"adminremote", "admincentral", "adminhub", "adminzone", "adminarea", "admindash", "adminportal",
"admingate", "adminconsole", "adminsuite", "admincenter", "adminbase", "adminnode", "admincluster",
"secureadmin", "privateadmin", "restrictedadmin", "protectedadmin", "internaladmin", "corpadmin",
"enterpriseadmin", "businessadmin", "companyadmin", "orgadmin", "siteadmin", "portaladmin",
"myadmin", "youradmin", "youradm", "uadmin", "iadmin", "eadmin", "aadmin", "sadmin", "radmin",
"vadmin", "wadmin", "xadmin", "yadmin", "zadmin", "qadmin", "radmin01", "sadmin01", "tadmin01",
"adminus", "admineu", "adminasia", "adminapac", "adminemea", "adminna", "adminsa", "adminafrica",
"adminwest", "admineast", "adminnorth", "adminsouth", "admincentral2", "adminedge", "adminfog",
"admincloud", "adminhybrid", "adminbaremetal", "adminvm", "admincontainer", "admink8s", "admindocker",
"adminaws", "adminazure", "admingcp", "admindigitalocean", "adminlinode", "adminvultr", "adminheroku",
"adminpanel01", "adminpanel02", "adminpanel03", "adminpanel04", "adminpanel05", "adminpanel06",
"adminpanel07", "adminpanel08", "adminpanel09", "adminpanel10", "cp01", "cp02", "cp03", "cp04", "cp05",
"control01", "control02", "control03", "control04", "control05", "dashboard01", "dashboard02", "dashboard03",
"dashboard04", "dashboard05", "masteradmin01", "masteradmin02", "masteradmin03", "masteradmin04", "masteradmin05",
"superadmin01", "superadmin02", "superadmin03", "superadmin04", "superadmin05", "rootadmin01", "rootadmin02",
"globaladmin01", "globaladmin02", "headadmin01", "headadmin02", "leadadmin01", "leadadmin02", "coreadmin01",
"primeadmin01", "eliteadmin01", "ultraadmin01", "megadmin01", "hyperadmin01", "adminnew", "adminold",
"adminlive2", "adminstage2", "admintest2", "admindev2", "adminbeta2", "adminalpha2", "adminprod2",
"adminsecured", "adminprotected", "adminrestricted", "adminconfidential", "adminprivate", "adminvault",
"adminsafe", "admintrusted", "adminverified", "adminofficial", "adminmaster", "adminslave", "adminreplica",
"adminstandby", "adminactive", "adminpassive", "adminprimary2", "adminsecondary2", "adminbackup2"
]

# ============ FUNGSI ============

def banner():
    print(f"""{RED}
╔══════════════════════════════════════════════════════╗
║   ███╗   ███╗ █████╗ ███╗   ██╗ ██████╗ ███████╗     ║
║   ████╗ ████║██╔══██╗████╗  ██║██╔════╝ ██╔════╝     ║
║   ██╔████╔██║███████║██╔██╗ ██║██║  ███╗███████╗     ║
║   ██║╚██╔╝██║██╔══██║██║╚██╗██║██║   ██║╚════██║     ║
║   ██║ ╚═╝ ██║██║  ██║██║ ╚████║╚██████╔╝███████║     ║
║   ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚══════╝     ║
╚══════════════════════════════════════════════════════╝{RESET}
""")

def admin_scanner(target):
    print(f"\n{YELLOW}[>] ADMIN SCANNER AKTIF - 500+ PAYLOAD DIJAMIN{RESET}")
    found = []
    for path in ADMIN_PAYLOADS:
        url = urljoin(target, path)
        try:
            r = requests.get(url, timeout=5, verify=False)
            if r.status_code == 200:
                print(f"{GREEN}[✓] FOUND: {url}{RESET}")
                found.append(url)
            elif r.status_code in [401, 403]:
                print(f"{BLUE}[!] PROTECTED: {url}{RESET}")
            else:
                print(f"{RED}[x] NOT: {url}{RESET}")
        except:
            print(f"{RED}[!] ERROR: {url}{RESET}")
    print(f"\n{GREEN}[+] DITEMUKAN {len(found)} ADMIN PANEL{RESET}")
    return found

def subdo_scanner(domain):
    print(f"\n{YELLOW}[>] SUBDO SCANNER AKTIF - 800+ PAYLOAD{RESET}")
    found = []
    for sub in SUBDO_PAYLOADS:
        subdomain = f"{sub}.{domain}"
        try:
            r = requests.get(f"http://{subdomain}", timeout=5, verify=False)
            if r.status_code == 200:
                print(f"{GREEN}[✓] ACTIVE: {subdomain}{RESET}")
                found.append(subdomain)
        except:
            print(f"{RED}[x] DEAD: {subdomain}{RESET}")
    print(f"\n{GREEN}[+] DITEMUKAN {len(found)} SUBDOMAIN{RESET}")
    return found

def extract_links(target):
    print(f"\n{YELLOW}[>] EKSTRAK LINK BERJALAN{RESET}")
    links = set()
    try:
        r = requests.get(target, timeout=10, verify=False)
        soup = BeautifulSoup(r.text, 'html.parser')
        for a in soup.find_all('a', href=True):
            url = urljoin(target, a['href'])
            links.add(url)
        for link in links:
            print(f"{BLUE}[*] {link}{RESET}")
    except Exception as e:
        print(f"{RED}[!] GAGAL EKSTRAK: {e}{RESET}")
    print(f"\n{GREEN}[+] TOTAL {len(links)} LINK{RESET}")
    return list(links)

def hash_cracker():
    print(f"\n{YELLOW}[>] HASH CRACKER - WORDLIST: wordlist.txt{RESET}")
    try:
        with open("wordlist.txt", "r") as f:
            words = f.read().splitlines()
        target_hash = input(f"{BLUE}[?] MASUKAN HASH (md5/sha1): {RESET}")
        print(f"{MAGENTA}[~] BRUTEFORCE DIMULAI...{RESET}")
        for word in words:
            if hashlib.md5(word.encode()).hexdigest() == target_hash:
                print(f"{GREEN}[✓] CRACKED: {word}{RESET}")
                return word
            elif hashlib.sha1(word.encode()).hexdigest() == target_hash:
                print(f"{GREEN}[✓] CRACKED: {word}{RESET}")
                return word
        print(f"{RED}[x] GAGAL CRACK{RESET}")
    except FileNotFoundError:
        print(f"{RED}[!] wordlist.txt TIDAK DITEMUKAN!{RESET}")

def sqli_scanner(target):
    print(f"\n{YELLOW}[>] SQLI SCANNER - TARGET PARAMETER{RESET}")
    params = ['id', 'product_id', 'page', 'view', 'cat', 'category', 'post', 'article']
    payload = "' OR '1'='1"
    vulnerable = []
    for param in params:
        test_url = f"{target}?{param}={payload}"
        try:
            r = requests.get(test_url, timeout=5, verify=False)
            if "mysql" in r.text.lower() or "sql" in r.text.lower() or "syntax" in r.text.lower():
                print(f"{GREEN}[✓] VULN: {test_url}{RESET}")
                vulnerable.append(test_url)
        except:
            pass
    return vulnerable

def xss_scanner(target):
    print(f"\n{YELLOW}[>] XSS SCANNER - SEARCH PARAMETER{RESET}")
    payload = "<script>alert('XORA')</script>"
    try:
        r = requests.get(target, timeout=5, verify=False)
        soup = BeautifulSoup(r.text, 'html.parser')
        search_inputs = soup.find_all('input', {'type': 'text', 'name': ['q', 's', 'search', 'query']})
        if search_inputs:
            for inp in search_inputs:
                param = inp.get('name')
                test_url = f"{target}?{param}={payload}"
                r2 = requests.get(test_url, timeout=5, verify=False)
                if payload in r2.text:
                    print(f"{GREEN}[✓] XSS VULN: {test_url}{RESET}")
    except:
        print(f"{RED}[!] GAGAL SCAN XSS{RESET}")

def main():
    banner()
    while True:
        print(f"\n{MAGENTA}╔════════════════════════════════════════╗{RESET}")
        print(f"{MAGENTA}║ 1. Admin Scanner (500+ payload)       ║{RESET}")
        print(f"{MAGENTA}║ 2. Subdo Scanner (800+ payload)       ║{RESET}")
        print(f"{MAGENTA}║ 3. Extract Link                        ║{RESET}")
        print(f"{MAGENTA}║ 4. HashCracker (wordlist.txt)          ║{RESET}")
        print(f"{MAGENTA}║ 5. SQLI Scanner                        ║{RESET}")
        print(f"{MAGENTA}║ 6. XSS Scanner                         ║{RESET}")
        print(f"{MAGENTA}║ 7. Exit                                ║{RESET}")
        print(f"{MAGENTA}╚════════════════════════════════════════╝{RESET}")
        
        choice = input(f"{GREEN}root@Mangsz:~$ {RESET}")
        
        if choice == '1':
            url = input(f"{BLUE}[?] TARGET URL: {RESET}")
            admin_scanner(url)
        elif choice == '2':
            domain = input(f"{BLUE}[?] DOMAIN (contoh: target.com): {RESET}")
            subdo_scanner(domain)
        elif choice == '3':
            url = input(f"{BLUE}[?] TARGET URL: {RESET}")
            extract_links(url)
        elif choice == '4':
            hash_cracker()
        elif choice == '5':
            url = input(f"{BLUE}[?] TARGET URL DASAR (contoh: https://target.com/page): {RESET}")
            sqli_scanner(url)
        elif choice == '6':
            url = input(f"{BLUE}[?] TARGET URL : {RESET}")
            xss_scanner(url)
        elif choice == '7':
            print(f"{RED}[!] TOOLS OUT{RESET}")
            sys.exit(0)

if __name__ == "__main__":
    main()
