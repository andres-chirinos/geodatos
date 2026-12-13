---
type: "Dataset"
title: "Plan Director Cuenca Río San Pedro - Municipios_ Bolivia"
description: "El mapa muestra los 19 municipios que conforman la cuenca del río San Pedro. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_municipios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_municipios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_municipios/metadata.json"
    title: "Metadatos de geonode:criosanpedro_municipios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_municipios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río San Pedro - Municipios_ Bolivia"
    alt_label:
      - "geonode:criosanpedro_municipios"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_municipios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_municipios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 456596
      sha256: "58298e2c62566ea05d1b6ff448d511da257b2676121dcbc7d69e3af57b3dd36a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_municipios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1130552
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_municipios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 115947
      sha256: "cff82e886a293457c3e53021d77fe9eb739c1954c00005fe459590365cff2019"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_municipios/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_municipios/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_municipios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.004171, -19.245982, -65.164365, -17.683335]
---

# Plan Director Cuenca Río San Pedro - Municipios_ Bolivia

El mapa muestra los 19 municipios que conforman la cuenca del río San Pedro. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:criosanpedro_municipios`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_municipios`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_municipios)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-67.004171, -19.245982, -65.164365, -17.683335]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_municipios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_municipios) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_municipios`).
[^metadata]: Metadatos de geonode:criosanpedro_municipios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_municipios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_municipios/datapackage.json`).
