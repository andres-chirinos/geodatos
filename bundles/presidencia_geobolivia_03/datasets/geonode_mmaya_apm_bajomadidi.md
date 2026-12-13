---
type: "Dataset"
title: "Área Municipal de Conservación y Manejo del Bajo Madidi - GAM Ixiamas"
description: "Información geográfica del Área Municipal de Conservación y Manejo del Bajo Madidi, creada mediante la Ley Autonómica Municipal Nº 015/2019 de fecha 29 de mayo de 2019. Tiene como objetivo conservar muestras representativas de las ecorregiones del bosque amazónico, bosque amazónico preandino, bosqu…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_bajomadidi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_bajomadidi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_bajomadidi/metadata.json"
    title: "Metadatos de geonode:mmaya_apm_bajomadidi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_bajomadidi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Municipal de Conservación y Manejo del Bajo Madidi - GAM Ixiamas"
    alt_label:
      - "geonode:mmaya_apm_bajomadidi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_bajomadidi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_bajomadidi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48986
      sha256: "1a6462cbd61f37d733643f78628cda212031b5df75bfb9f455ab3786ccf319a8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_bajomadidi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 111742
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_bajomadidi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33636
      sha256: "23cf67c02ec29f4bf1546d0f33009695af01defea20c62c1534106ef59bc5d93"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_bajomadidi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_bajomadidi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_bajomadidi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.599983, -13.355322, -66.917416, -11.860982]
---

# Área Municipal de Conservación y Manejo del Bajo Madidi - GAM Ixiamas

Información geográfica del Área Municipal de Conservación y Manejo del Bajo Madidi, creada mediante la Ley Autonómica Municipal Nº 015/2019 de fecha 29 de mayo de 2019. Tiene como objetivo conservar muestras representativas de las ecorregiones del bosque amazónico, bosque amazónico preandino, bosque amazónico de inundación, así como ecorregión del Cerrado Paceño ubicadas en el municipio de Ixiamas contribuyendo a mejorar la representatividad del patrimonio natural municipal, regional y nacional.

## Ficha técnica

- **Capa original:** `geonode:mmaya_apm_bajomadidi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_bajomadidi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_bajomadidi)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.599983, -13.355322, -66.917416, -11.860982]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_bajomadidi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_bajomadidi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_bajomadidi`).
[^metadata]: Metadatos de geonode:mmaya_apm_bajomadidi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_bajomadidi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_bajomadidi/datapackage.json`).
