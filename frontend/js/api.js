const API_BASE = "/api";
const Api = {
  token: localStorage.getItem("caderneta_token"),
  async request(path, options = {}) {
    const headers = {"Content-Type":"application/json", ...(options.headers || {})};
    if (this.token) headers.Authorization = `Bearer ${this.token}`;
    const response = await fetch(`${API_BASE}${path}`, {...options, headers});
    let result;
    try { result = await response.json(); } catch { throw new Error("Resposta inválida do servidor."); }
    if (!response.ok || result.success === false) throw new Error(result.detail || result.message || "Ocorreu um erro.");
    return result.data;
  },
  async login(username,password) { const data=await this.request("/auth/login",{method:"POST",body:JSON.stringify({username,password})}); this.token=data.token; localStorage.setItem("caderneta_token",data.token); return data; },
  async logout(){try{await this.request("/auth/logout",{method:"POST"});}finally{this.token=null;localStorage.removeItem("caderneta_token");}},
  get(path){return this.request(path)}, post(path,data){return this.request(path,{method:"POST",body:JSON.stringify(data)})},
  patch(path,data){return this.request(path,{method:"PATCH",body:JSON.stringify(data)})}
};
