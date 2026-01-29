import { Link } from "react-router-dom";

export default function PropertyCard({ property }) {
  return (
    <div className="glass-panel" style={{ 
      overflow: 'hidden', 
      transition: 'all 0.3s ease',
      height: '100%',
      display: 'flex',
      flexDirection: 'column'
    }}>
      <div style={{ height: '200px', background: '#2d3748', position: 'relative' }}>
        {property.cover_image ? (
          <img 
            src={property.cover_image} 
            alt={property.title}
            style={{ width: '100%', height: '100%', objectFit: 'cover' }} 
          />
        ) : (
          <div style={{ 
            height: '100%', 
            display: 'flex', 
            alignItems: 'center', 
            justifyContent: 'center',
            color: 'var(--text-secondary)'
          }}>
            No Image
          </div>
        )}
        <div style={{
          position: 'absolute',
          top: '10px',
          right: '10px',
          background: 'var(--accent)',
          color: 'white',
          padding: '4px 12px',
          borderRadius: '20px',
          fontSize: '0.8rem',
          fontWeight: '600'
        }}>
          {property.transaction_type}
        </div>
      </div>
      
      <div style={{ padding: '20px', flex: 1, display: 'flex', flexDirection: 'column' }}>
        <h3 style={{ marginBottom: '8px', fontSize: '1.2rem' }}>{property.title}</h3>
        <p style={{ color: 'var(--text-secondary)', fontSize: '0.9rem', marginBottom: '16px' }}>
          {property.city}, {property.state}
        </p>
        
        <div style={{ marginTop: 'auto', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          <span style={{ fontSize: '1.1rem', fontWeight: '700', color: 'var(--success)' }}>
            ₦{property.price.toLocaleString()}
          </span>
          <Link 
            to={`/property/${property.id}`}
            style={{ 
              color: 'var(--accent)', 
              fontWeight: '600',
              fontSize: '0.9rem'
            }}
          >
            View Details →
          </Link>
        </div>
      </div>
    </div>
  );
}
