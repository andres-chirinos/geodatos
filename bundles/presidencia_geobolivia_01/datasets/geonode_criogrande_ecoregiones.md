---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Ecorregiones_ Bolivia"
description: "El mapa muestra información de cobertura de Ecorregiones en la Cuenca del Plan Director del Río Grande, presente las siguientes categorías: Puna Norteña, Amazonia, Sabana Inundable, Bosque Chiquitano, Gran Chaco, Yungas, Bosque Tucumano - Boliviano, Chaco serrano y Bosque Interandinos. Dato del Vic…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_ecoregiones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_ecoregiones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_ecoregiones/metadata.json"
    title: "Metadatos de geonode:criogrande_ecoregiones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_ecoregiones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Ecorregiones_ Bolivia"
    alt_label:
      - "geonode:criogrande_ecoregiones"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criogrande_ecoregiones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_ecoregiones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1701938
      sha256: "4c7a003e361f282e1bfdacb9c7bd7273ac68a87159561dbcc0f7a6dca6f5e2ed"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_ecoregiones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3901289
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_ecoregiones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 225800
      sha256: "8987b755adb08d9c97030713c933f5b880aad74d20e3569d1a7d86597e8c156c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_ecoregiones/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_ecoregiones/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_ecoregiones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -20.100009, -62.472788, -15.924169]
---

# Plan Director de la Cuenca Río Grande - Ecorregiones_ Bolivia

El mapa muestra información de cobertura de Ecorregiones en la Cuenca del Plan Director del Río Grande, presente las siguientes categorías: Puna Norteña, Amazonia, Sabana Inundable, Bosque Chiquitano, Gran Chaco, Yungas, Bosque Tucumano - Boliviano, Chaco serrano y Bosque Interandinos. Dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016.

## Ficha técnica

- **Capa original:** `geonode:criogrande_ecoregiones`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criogrande_ecoregiones`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_ecoregiones)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-66.892401, -20.100009, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_ecoregiones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_ecoregiones) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_ecoregiones`).
[^metadata]: Metadatos de geonode:criogrande_ecoregiones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_ecoregiones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_ecoregiones/datapackage.json`).
