import React, { useState, useEffect } from 'react'
import api from './api'

function App() {
  const [transactions, setTransactions] = useState([]);
  const [formData, setFormData] = useState({
    amount: '',
    category: '',
    description: '',
    is_income: false,
    date: ''
  })

  const fetchTransactions = async () => {
    const reponse = await api.get('/transaction/transactions_all/');
    setTransactions(reponse.data);
  }

  useEffect(() => {
    fetchTransactions();
  }, [])

  const handleInputChange = (e) => {
    const value = e.target.type === 'checkbox' ? e.target.checked : e.target.value;
    setFormData({
      ...formData,
      [e.target.name]: value,
    })
  }

  const handleSubmitLogic = async (e) => {
    try {

      e.preventDefault;
      await api.post('/transaction/', formData, {
        headers: {
          'Content-Type': 'application/json'
        }
      });
      fetchTransactions();
      setFormData({
        amount: register(amount).value || "",
        category: register(category).value || "",
        description: register(description).value || "",
        is_income: register(is_income).value || false,
        date: register(date).value || ""
      })
    }
    catch (error) {
      console.error("Error submitting form:", error);
    }
  }
  return (
    <div className='w-screen h-screen bg-gray-100'>
      <nav className="bg-blue-600 text-white p-4">
        <div className="container mx-auto flex items-center justify-between">
          <a href="#" className="text-lg font-bold">Finance App</a>
          <ul className="flex space-x-4">
            <li><a href="#" className="hover:text-gray-300">Home</a></li>
            <li><a href="#" className="hover:text-gray-300">About</a></li>
            <li><a href="#" className="hover:text-gray-300">Contact</a></li>
          </ul>
        </div>
      </nav>
      <div className='container mx-auto'>
        <form onSubmit={handleSubmitLogic}>
          <div className='mb-3 mt-3'>
            <label htmlFor="amount" className='block text-sm font-medium text-gray-700'>
              Amount
            </label>
            <input
              type="text"
              className='block w-full rounded-md border border-gray-300 px-3 py-2 text-sm text-gray-900 shadow-sm focus:border-blue-500 focus:ring focus:ring-blue-200 focus:ring-opacity-50'
              placeholder='Enter amount'
              name='amount'
              id='amount'
              onChange={handleInputChange} />
          </div>
          <div className='mb-3'>
            <label htmlFor="category" className='block text-sm font-medium text-gray-700'>
              Category
            </label>
            <input
              type="text"
              className='block w-full rounded-md border border-gray-300 px-3 py-2 text-sm text-gray-900 shadow-sm focus:border-blue-500 focus:ring focus:ring-blue-200 focus:ring-opacity-50'
              placeholder='Enter category'
              name='category'
              id='category'
              onChange={handleInputChange} />
          </div>
          <div className='mb-3 '>
            <label htmlFor="description" className='block text-sm font-medium text-gray-700'>
              Description
            </label>
            <input
              type="text"
              className='block w-full rounded-md border border-gray-300 px-3 py-2 text-sm text-gray-900 shadow-sm focus:border-blue-500 focus:ring focus:ring-blue-200 focus:ring-opacity-50'
              placeholder='Enter description'
              name='description'
              id='description'
              onChange={handleInputChange} />
          </div>
          <div className=' flex gap-5 align-items mb-3'>
            <label htmlFor="description" className='block text-sm font-medium text-gray-700'>
              Income ?
            </label>
            <input
              type="checkbox"
              name='is_income'
              id='is_income'
              onChange={handleInputChange} />
          </div>
          <div className='mb-3 '>
            <label htmlFor="date" className='block text-sm font-medium text-gray-700'>
              Date
            </label>
            <input
              type="text"
              className='block w-full rounded-md border border-gray-300 px-3 py-2 text-sm text-gray-900 shadow-sm focus:border-blue-500 focus:ring focus:ring-blue-200 focus:ring-opacity-50'
              placeholder='Enter date'
              name='date'
              id='date'
              onChange={handleInputChange} />
          </div>

          <button type='submit' className='bg-blue-600 hover:bg-blue-700 text-white font-medium py-2 px-4 rounded'>Submit</button>

        </form>
      </div>
      <table className='min-w-full divide-y divide-gray-200 border border-gray-300'>
        <thead className="bg-gray-100">
          <tr>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Amount</th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Category</th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Description</th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Income ?</th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Date</th>
          </tr>
        </thead>
        <tbody className="bg-white divide-y divide-gray-200">
          {transactions.map((transaction) => {
            return (
              <tr className="odd:bg-gray-50 hover:bg-gray-100" key={transaction.id}>
                <td className="px-6 py-4 whitespace-nowrap">{transaction.amount}</td>
                <td className="px-6 py-4 whitespace-nowrap">{transaction.category}</td>
                <td className="px-6 py-4 whitespace-nowrap">{transaction.description}</td>
                <td className="px-6 py-4 whitespace-nowrap">{transaction.is_income ? 'Yes' :'No'}</td>
                <td className="px-6 py-4 whitespace-nowrap">{transaction.date}</td>
              </tr>
            )
          })}
        </tbody>
      </table>
    </div>
  )
}

export default App