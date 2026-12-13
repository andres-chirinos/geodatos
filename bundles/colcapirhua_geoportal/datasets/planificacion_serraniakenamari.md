---
type: "Dataset"
title: "serraniaKenamari"
description: "Limites Serrania de Kenamari"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_serraniakenamari"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_serraniakenamari)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_serraniakenamari/metadata.json"
    title: "Metadatos de Planificacion:serraniaKenamari en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_serraniakenamari/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "serraniaKenamari"
    alt_label:
      - "Planificacion:serraniaKenamari"
      - "geodatosbolivia_colcapirhua_geoportal_planificacion_serraniakenamari"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_serraniakenamari/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3399
      sha256: "8750c093ee7da9c7c08308f0bb3c0b35964f71448522aad9293fcf6fd0898d11"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_serraniakenamari/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2882
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/colcapirhua_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_serraniakenamari/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_serraniakenamari/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_serraniakenamari/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.254482, -17.428874, -66.224103, -17.412608]
---

# serraniaKenamari

Limites Serrania de Kenamari

## Ficha técnica

- **Capa original:** `Planificacion:serraniaKenamari`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_planificacion_serraniakenamari`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_serraniakenamari)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.254482, -17.428874, -66.224103, -17.412608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_serraniakenamari/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_serraniakenamari) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_serraniakenamari`).
[^metadata]: Metadatos de Planificacion:serraniaKenamari en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_serraniakenamari/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_serraniakenamari/datapackage.json`).
