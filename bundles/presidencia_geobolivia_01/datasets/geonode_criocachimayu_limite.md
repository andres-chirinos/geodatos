---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu – Límite Cuenca_ Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Cachimayu ubicada en los departamentos Chuquisaca y Potosí, con una superficie de 1.667 Km2. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_limite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_limite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_limite/metadata.json"
    title: "Metadatos de geonode:criocachimayu_limite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_limite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cachimayu – Límite Cuenca_ Bolivia"
    alt_label:
      - "geonode:criocachimayu_limite"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_limite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_limite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 142586
      sha256: "ead1e08a108c59334b608f0a094a5c1d31de3fc48a43c4e0f75a7606f2c78dc8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_limite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 280849
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_limite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39292
      sha256: "c4e99e7b0a46240940a628040fbcdf6cd712aa31a98a63ebf0a03882d66d608c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_limite/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_limite/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_limite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.861014, -19.313332, -65.16711, -18.701649]
---

# Plan Director Cuenca Río Cachimayu – Límite Cuenca_ Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río Cachimayu ubicada en los departamentos Chuquisaca y Potosí, con una superficie de 1.667 Km2. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:criocachimayu_limite`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_limite`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_limite)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.861014, -19.313332, -65.16711, -18.701649]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_limite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_limite) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocachimayu_limite`).
[^metadata]: Metadatos de geonode:criocachimayu_limite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_limite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocachimayu_limite/datapackage.json`).
