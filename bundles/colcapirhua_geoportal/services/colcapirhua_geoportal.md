---
type: "Service"
title: "Geoportal del Gobierno Municipal de Colcapirhua"
description: "Servicio geográfico colcapirhua.geoportal (Geoportal del Gobierno Municipal de Colcapirhua) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
  - "wfs"
  - "wms"
sources:
  - id: "directorio"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json"
    title: "Directorio de geoservidores de Bolivia (descubrir/directorio.json)"
  - id: "ows"
    resource: "https://geoserver.geotec-srl.com/geoserver/ows"
    title: "Endpoint OGC OWS de colcapirhua.geoportal"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Geoportal del Gobierno Municipal de Colcapirhua"
    alt_label:
      - "colcapirhua.geoportal"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/servicios-ogc-bolivia"
    - predicate: "skos:exactMatch"
      ref: "geodatos:catalogo/services/colcapirhua_geoportal"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/catalog.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://geoserver.geotec-srl.com/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://geoserver.geotec-srl.com/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Geoportal del Gobierno Municipal de Colcapirhua

Servicio institucional identificado como `colcapirhua.geoportal` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geoserver.geotec-srl.com/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 28.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (descubrir/directorio.json) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json`).
[^ows]: Endpoint OGC OWS de colcapirhua.geoportal (`https://geoserver.geotec-srl.com/geoserver/ows`).
