---
type: "Service"
title: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
description: "Servicio geográfico lapaz.ssem (Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz) registrado en el catálogo geodatos de Bolivia."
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
    resource: "https://ssem.lapaz.bo/geoserver/ows"
    title: "Endpoint OGC OWS de lapaz.ssem"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    alt_label:
      - "lapaz.ssem"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      ref: "geodatos:lapaz_ssem/"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/catalog.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "ogc-wfs/1.0.0"
      ref: "https://ssem.lapaz.bo/geoserver/ows?service=WFS&request=GetCapabilities"
    - standard: "ogc-wms/1.3.0"
      ref: "https://ssem.lapaz.bo/geoserver/ows?service=WMS&request=GetCapabilities"
---

# Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz

Servicio institucional identificado como `lapaz.ssem` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://ssem.lapaz.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS activo, WMS activo.
- **Datasets archivados:** 109.
- **Bundles hermanos:** `geodatos:lapaz_ssem/`.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de lapaz.ssem (`https://ssem.lapaz.bo/geoserver/ows`).
