---
type: "Dataset"
title: "Área Natural de Manejo Integrado CURICHI CUAJO - GAM Buena Vista"
description: "Información geográfica del Área Natural de Manejo Integrado CURICHI CUAJO, creada mediante la Ley Autonómica Municipal No. 004/2014 de fecha 25 de febrero de 2014. Ubicada en la jurisdicción territorial del Municipio de Buena Vista del departamento de Santa Cruz"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_curichi_cuajo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_curichi_cuajo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_curichi_cuajo/metadata.json"
    title: "Metadatos de geonode:mmaya_curichi_cuajo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_curichi_cuajo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado CURICHI CUAJO - GAM Buena Vista"
    alt_label:
      - "geonode:mmaya_curichi_cuajo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_curichi_cuajo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_curichi_cuajo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4962
      sha256: "e1997e0c77fce54db04c3add47d69848b85dab26b115f9a9332c44a3bdac6020"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_curichi_cuajo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 995
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_curichi_cuajo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17153
      sha256: "793a3d7898dea6e5b8bd5d7691f3dd32feb1f06a6a4f1ec7ce14be5fce1ff076"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_curichi_cuajo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_curichi_cuajo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_curichi_cuajo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.670839, -17.486227, -63.653051, -17.464513]
---

# Área Natural de Manejo Integrado CURICHI CUAJO - GAM Buena Vista

Información geográfica del Área Natural de Manejo Integrado CURICHI CUAJO, creada mediante la Ley Autonómica Municipal No. 004/2014 de fecha 25 de febrero de 2014. Ubicada en la jurisdicción territorial del Municipio de Buena Vista del departamento de Santa Cruz

## Ficha técnica

- **Capa original:** `geonode:mmaya_curichi_cuajo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_curichi_cuajo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_curichi_cuajo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.670839, -17.486227, -63.653051, -17.464513]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_curichi_cuajo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_curichi_cuajo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_curichi_cuajo`).
[^metadata]: Metadatos de geonode:mmaya_curichi_cuajo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_curichi_cuajo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_curichi_cuajo/datapackage.json`).
