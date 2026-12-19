---
type: "Service"
title: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
description: "Servicio geográfico mhe.geoportal (Geoportal del Viceministerio de Electricidad y Energías Renovables) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
  - "wfs"
  - "wms"
sources:
  - id: "directorio"
    resource: "/classifications/geoservidores_bolivia.csv"
    title: "Directorio de geoservidores de Bolivia"
  - id: "ows"
    resource: "https://geoportal.mhe.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de mhe.geoportal"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    alt_label:
      - "mhe.geoportal"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      ref: "geodatos:mhe_geoportal/"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/catalog.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://geoportal.mhe.gob.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://geoportal.mhe.gob.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Geoportal del Viceministerio de Electricidad y Energías Renovables

Servicio institucional identificado como `mhe.geoportal` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoportal.mhe.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 296.
- **Bundles hermanos:** `geodatos:mhe_geoportal/`.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de mhe.geoportal (`https://geoportal.mhe.gob.bo/geoserver/ows`).
