---
type: "Service"
title: "Infraestructura de Datos Espaciales del Gobierno Autónomo Municipal de La Paz"
description: "Servicio geográfico lapaz.ide (Infraestructura de Datos Espaciales del Gobierno Autónomo Municipal de La Paz) registrado en el catálogo geodatos de Bolivia."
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
    resource: "http://ide.lapaz.bo/geoserver/ows"
    title: "Endpoint OGC OWS de lapaz.ide"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "service"
  labels:
    pref_label:
      es: "Infraestructura de Datos Espaciales del Gobierno Autónomo Municipal de La Paz"
    alt_label:
      - "lapaz.ide"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      path: "/concepts/servicios-ogc-bolivia.md"
  metadata:
    - standard: "dcat/3.0"
      ref: "http://ide.lapaz.bo/geoserver/ows"
      publisher:
        name: "Infraestructura de Datos Espaciales del Gobierno Autónomo Municipal de La Paz"
---

# Infraestructura de Datos Espaciales del Gobierno Autónomo Municipal de La Paz

Servicio institucional identificado como `lapaz.ide` en el inventario de geoservidores de Bolivia.[^directorio]

## Estado y capacidades

- **Endpoint OWS:** `http://ide.lapaz.bo/geoserver/ows` (HTTP (sin descriptor data-service Layer 2 por requerir HTTPS))[^ows]
- **Servicios declarados:** WFS inactivo, WMS inactivo.
- **Datasets archivados:** 0.

[^directorio]: Directorio de geoservidores de Bolivia (`/classifications/geoservidores_bolivia.csv`).
[^ows]: Endpoint OGC OWS de lapaz.ide (`http://ide.lapaz.bo/geoserver/ows`).
