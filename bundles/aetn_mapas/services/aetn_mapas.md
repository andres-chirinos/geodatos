---
type: "Service"
title: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
description: "Servicio geográfico aetn.mapas (Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "directorio"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json"
    title: "Directorio de geoservidores de Bolivia (descubrir/directorio.json)"
  - id: "ows"
    resource: "https://mapas.aetn.gob.bo/geoserver/ows"
    title: "Endpoint OGC OWS de aetn.mapas"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-16T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
    alt_label:
      - "aetn.mapas"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/servicios-ogc-bolivia"
    - predicate: "skos:exactMatch"
      ref: "geodatos:catalogo/services/aetn_mapas"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/catalog.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
---

# Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear

Servicio institucional identificado como `aetn.mapas` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://mapas.aetn.gob.bo/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 5.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (descubrir/directorio.json) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/directorio.json`).
[^ows]: Endpoint OGC OWS de aetn.mapas (`https://mapas.aetn.gob.bo/geoserver/ows`).
