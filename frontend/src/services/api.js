import axios from 'axios'

export const getProductionData = async () => {
  const response = await axios.get('/api/production')
  return response.data
}
