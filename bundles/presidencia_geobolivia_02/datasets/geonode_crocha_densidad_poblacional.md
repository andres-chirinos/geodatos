---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Población por Microcuencas, Bolivia"
description: "El mapa muestra la población por microcuencas de la Cuenca del Río Rocha del Departamento de Cochabamba, con datos del Instituto Nacional de Estadística (INE) censo 2012, con categorías: Muy Baja, Baja, Media, Alta y Muy Alta, información del Viceministerio de Recursos Hídricos y Riego, ha mayo del…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_densidad_poblacional"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_densidad_poblacional)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_densidad_poblacional/metadata.json"
    title: "Metadatos de geonode:crocha_densidad_poblacional en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_densidad_poblacional/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Población por Microcuencas, Bolivia"
    alt_label:
      - "geonode:crocha_densidad_poblacional"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_densidad_poblacional"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_densidad_poblacional/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 565443
      sha256: "c620eb004b7bb6a1a47a230d639c866dcfac4909933b8f3959c2eeafbaf69cf4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_densidad_poblacional/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1526659
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_densidad_poblacional/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 161855
      sha256: "2fdfd6094383d90fbd890355dcb37cdb1015d8adb3abff41e9f34d3d2788d167"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_densidad_poblacional/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_densidad_poblacional/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_densidad_poblacional/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.536191, -17.870027, -65.574648, -17.231247]
---

# Plan Director Cuenca Río Rocha - Población por Microcuencas, Bolivia

El mapa muestra la población por microcuencas de la Cuenca del Río Rocha del Departamento de Cochabamba, con datos del Instituto Nacional de Estadística (INE) censo 2012, con categorías: Muy Baja, Baja, Media, Alta y Muy Alta, información del Viceministerio de Recursos Hídricos y Riego, ha mayo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_densidad_poblacional`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_densidad_poblacional`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_densidad_poblacional)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 68
- **Extensión WGS84:** `[-66.536191, -17.870027, -65.574648, -17.231247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_densidad_poblacional/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_densidad_poblacional) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_densidad_poblacional`).
[^metadata]: Metadatos de geonode:crocha_densidad_poblacional en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_densidad_poblacional/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_densidad_poblacional/datapackage.json`).
