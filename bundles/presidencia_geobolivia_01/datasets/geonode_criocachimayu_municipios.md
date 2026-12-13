---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu – Municipios_ Bolivia"
description: "El mapa muestra los 10 municipios que conforman la cuenca del río Cachimayu. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_municipios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_municipios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_municipios/metadata.json"
    title: "Metadatos de geonode:criocachimayu_municipios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_municipios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cachimayu – Municipios_ Bolivia"
    alt_label:
      - "geonode:criocachimayu_municipios"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_municipios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_municipios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 438236
      sha256: "40fd5084c273fe0cc16cedb73707333d2786dcbbce93d827b79e236dc36f5b10"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_municipios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 955904
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_municipios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 92855
      sha256: "afbebdb435570480623165a0a714a94a03160ff6f4b839cfe5c3e06291556f38"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_municipios/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_municipios/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_municipios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.32676, -19.642438, -64.83838, -18.347009]
---

# Plan Director Cuenca Río Cachimayu – Municipios_ Bolivia

El mapa muestra los 10 municipios que conforman la cuenca del río Cachimayu. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:criocachimayu_municipios`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_municipios`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_municipios)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-66.32676, -19.642438, -64.83838, -18.347009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_municipios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_municipios) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_municipios`).
[^metadata]: Metadatos de geonode:criocachimayu_municipios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_municipios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_municipios/datapackage.json`).
