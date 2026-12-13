---
type: "Dataset"
title: "Área Protegida Municipal Jardín de Cactáceas de Bolivia - GAM Comarapa"
description: "Información geográfica del Área Protegida Municipal Jardín de Cactáceas de Bolivia, creada mediante la Ordenanza Municipal Nº 06/2005 de fecha 11 de abril de 2005."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_jardin_de_las_cactaceas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_jardin_de_las_cactaceas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_jardin_de_las_cactaceas/metadata.json"
    title: "Metadatos de geonode:mmaya_jardin_de_las_cactaceas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_jardin_de_las_cactaceas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Jardín de Cactáceas de Bolivia - GAM Comarapa"
    alt_label:
      - "geonode:mmaya_jardin_de_las_cactaceas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_jardin_de_las_cactaceas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_jardin_de_las_cactaceas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13824
      sha256: "33c33a5db0dba36e1a27aa2d13117925d69604b585a616f7e9e30c25b3721c9e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_jardin_de_las_cactaceas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27673
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_jardin_de_las_cactaceas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25932
      sha256: "d60dfa9d133a5331add49891dc5a3a1da52a5d6f897a8b1426cf39ba4f074e4d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_jardin_de_las_cactaceas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_jardin_de_las_cactaceas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_jardin_de_las_cactaceas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.505888, -18.235649, -64.314193, -18.0788]
---

# Área Protegida Municipal Jardín de Cactáceas de Bolivia - GAM Comarapa

Información geográfica del Área Protegida Municipal Jardín de Cactáceas de Bolivia, creada mediante la Ordenanza Municipal Nº 06/2005 de fecha 11 de abril de 2005.

## Ficha técnica

- **Capa original:** `geonode:mmaya_jardin_de_las_cactaceas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_jardin_de_las_cactaceas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_jardin_de_las_cactaceas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.505888, -18.235649, -64.314193, -18.0788]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_jardin_de_las_cactaceas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_jardin_de_las_cactaceas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_jardin_de_las_cactaceas`).
[^metadata]: Metadatos de geonode:mmaya_jardin_de_las_cactaceas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_jardin_de_las_cactaceas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_jardin_de_las_cactaceas/datapackage.json`).
