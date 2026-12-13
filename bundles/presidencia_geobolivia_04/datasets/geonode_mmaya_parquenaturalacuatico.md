---
type: "Dataset"
title: "Área Protegida \"Parque Natural Acuático\" D-5 - GAM Oruro"
description: "Información Geográfica del Área Protegida \"Parque Natural Acuático\" D-5 creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, como área protegida del municipio de Oruro, zonas geográficas que, por sus características, sus particular…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenaturalacuatico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenaturalacuatico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenaturalacuatico/metadata.json"
    title: "Metadatos de geonode:mmaya_parquenaturalacuatico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenaturalacuatico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"Parque Natural Acuático\" D-5 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_parquenaturalacuatico"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenaturalacuatico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenaturalacuatico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3451
      sha256: "946ce7924e11f4e58c317dbc6682f9b66b265c4d944080c20f9d2f14fed2d57c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenaturalacuatico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2910
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenaturalacuatico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17360
      sha256: "da8edc240d1961b44d5233e6c2173f649dabcbcba1e7847e4ec8a610efb188a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenaturalacuatico/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenaturalacuatico/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenaturalacuatico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.15082, -18.034997, -67.13964, -18.022479]
---

# Área Protegida "Parque Natural Acuático" D-5 - GAM Oruro

Información Geográfica del Área Protegida "Parque Natural Acuático" D-5 creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, como área protegida del municipio de Oruro, zonas geográficas que, por sus características, sus particularidades y riquezas medioambientales y culturales, son consideradas como patrimonios de las orureñas y orureños, siendo su denominación y ubicación georreferencial bajo el Sistema WGS-84.

## Ficha técnica

- **Capa original:** `geonode:mmaya_parquenaturalacuatico`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenaturalacuatico`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenaturalacuatico)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.15082, -18.034997, -67.13964, -18.022479]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenaturalacuatico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenaturalacuatico) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parquenaturalacuatico`).
[^metadata]: Metadatos de geonode:mmaya_parquenaturalacuatico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenaturalacuatico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parquenaturalacuatico/datapackage.json`).
