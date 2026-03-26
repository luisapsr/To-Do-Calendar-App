// No topo, substitua useState(items) por:
const [items, setItems] = useState([]);
const API_BASE = 'http://localhost:8000';  // Mude para produção

// Adicione fetchTasks():
const fetchTasks = useCallback(async () => {
  try {
    const dateStr = selectedDate.toISOString().split('T')[0];
    const res = await fetch(`${API_BASE}/tasks/?date=${dateStr}`);
    const data = await res.json();
    setItems(data);
  } catch (e) { console.error('API error:', e); }
}, [selectedDate]);

useEffect(() => { fetchTasks(); }, [fetchTasks]);

// handleAddItem:
const handleAddItem = async (form) => {
  try {
    const res = await fetch(`${API_BASE}/tasks/`, {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(form)
    });
    if (res.ok) fetchTasks();  // Refresh
  } catch (e) { console.error(e); }
};

// onToggle, onDelete: similar com PUT/DELETE
const handleToggle = async (id) => {
  const item = items.find(i => i.id === id);
  await fetch(`${API_BASE}/tasks/${id}`, {
    method: 'PUT',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({ done: !item.done, status: !item.done ? 'finished' : 'ongoing' })
  });
  fetchTasks();
};

// No JSX, adicione link pro dashboard:
<div style={{position:'fixed', top:10, right:10}}>
  <a href="http://localhost:8000/admin" target="_blank" className="btn btn-outline">📊 Dashboard</a>
</div>