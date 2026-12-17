---
type: "Service"
title: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
description: "Servicio geográfico minedu.seie (Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación) registrado en el catálogo geodatos de Bolivia."
tags:
  - "service"
  - "ogc"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "directorio"
    resource: "/classifications/geoservidores_bolivia.csv"
    title: "Directorio de geoservidores de Bolivia"
  - id: "ows"
    resource: "https://seie.minedu.gob.bo:8443/geoserver/ows"
    title: "Endpoint OGC OWS de minedu.seie"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-17T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
    alt_label:
      - "minedu.seie"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      ref: "geodatos:minedu_seie/"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/catalog.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
---

# Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación

Servicio institucional identificado como `minedu.seie` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `https://seie.minedu.gob.bo:8443/geoserver/ows` (HTTPS)[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 6.
- **Bundles hermanos:** `geodatos:minedu_seie/`.
- **Catálogo STAC:** [`catalog.json`](https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/catalog.json).

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de minedu.seie (`https://seie.minedu.gob.bo:8443/geoserver/ows`).
