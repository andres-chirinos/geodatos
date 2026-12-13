---
type: "Dataset"
title: "Parque Urbano Central - GAM La Paz"
description: "Información geográfica del Parque Urbano Central, creado a través de la Ordenanza Municipal Nº 147/2000 HAM-HCM 117/2000, se declara como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parqueurbanocentral"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parqueurbanocentral)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parqueurbanocentral/metadata.json"
    title: "Metadatos de geonode:mmaya_parqueurbanocentral en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parqueurbanocentral/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque Urbano Central - GAM La Paz"
    alt_label:
      - "geonode:mmaya_parqueurbanocentral"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parqueurbanocentral"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parqueurbanocentral/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6893
      sha256: "3842c10dea96cf0b616c472e205004069b991a8b85fcb78eef5560c13c4e7929"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parqueurbanocentral/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5198
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parqueurbanocentral/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18576
      sha256: "3c25d1e490278278a11527c05a6f2e720b131f0edadd66f866ba4c7a0f4d402a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parqueurbanocentral/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parqueurbanocentral/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parqueurbanocentral/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.132156, -16.522891, -68.108973, -16.496313]
---

# Parque Urbano Central - GAM La Paz

Información geográfica del Parque Urbano Central, creado a través de la Ordenanza Municipal Nº 147/2000 HAM-HCM 117/2000, se declara como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_parqueurbanocentral`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parqueurbanocentral`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parqueurbanocentral)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.132156, -16.522891, -68.108973, -16.496313]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parqueurbanocentral/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parqueurbanocentral) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_parqueurbanocentral`).
[^metadata]: Metadatos de geonode:mmaya_parqueurbanocentral en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parqueurbanocentral/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_parqueurbanocentral/datapackage.json`).
