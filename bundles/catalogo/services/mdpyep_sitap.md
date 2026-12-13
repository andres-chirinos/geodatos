---
type: "Service"
title: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
description: "Servicio geográfico mdpyep.sitap (Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://geodata-bolivia.produccion.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de mdpyep.sitap"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    alt_label:
      - "mdpyep.sitap"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      ref: "geodatos:mdpyep_sitap/"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/catalog.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://geodata-bolivia.produccion.gob.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://geodata-bolivia.produccion.gob.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural

Servicio institucional identificado como `mdpyep.sitap` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://geodata-bolivia.produccion.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 275.
- **Bundles hermanos:** `geodatos:mdpyep_sitap/`.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de mdpyep.sitap (`https://geodata-bolivia.produccion.gob.bo/geoserver/ows`).
