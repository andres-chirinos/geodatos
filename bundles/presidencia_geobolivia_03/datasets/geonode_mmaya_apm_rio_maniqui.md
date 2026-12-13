---
type: "Dataset"
title: "Área Protegida Municipal Cuenca Alta de Río Maniqui - GAM San Borja"
description: "Información geográfica del Área Protegida Municipal Cuenca Alta de Río Maniqui, creada a través de la Ordenanza Municipal Nº 034/2007 de 15 de noviembre de 2007. Categorizada como Área Protegída Municipal, tiene como objetivo proteger la biodiversidad, la cobertura boscosa, las servidumbres ecológi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_rio_maniqui"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_rio_maniqui)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_rio_maniqui/metadata.json"
    title: "Metadatos de geonode:mmaya_apm_rio_maniqui en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_rio_maniqui/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Cuenca Alta de Río Maniqui - GAM San Borja"
    alt_label:
      - "geonode:mmaya_apm_rio_maniqui"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_rio_maniqui"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_rio_maniqui/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4833
      sha256: "329655a43c7e4679c4ab7f1722da26127f616d2a5766d22e9e802e784e53032e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_rio_maniqui/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3464
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_rio_maniqui/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21747
      sha256: "9b7ad308b1b22ca31e7f6c5ea680b5549978a279a033cf28df420fd077c6d6c4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_rio_maniqui/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_rio_maniqui/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_rio_maniqui/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.067776, -15.756375, -66.397526, -15.071286]
---

# Área Protegida Municipal Cuenca Alta de Río Maniqui - GAM San Borja

Información geográfica del Área Protegida Municipal Cuenca Alta de Río Maniqui, creada a través de la Ordenanza Municipal Nº 034/2007 de 15 de noviembre de 2007. Categorizada como Área Protegída Municipal, tiene como objetivo proteger la biodiversidad, la cobertura boscosa, las servidumbres ecológicas y los servicios de la Alta Cuenca del Río Maniqui.

## Ficha técnica

- **Capa original:** `geonode:mmaya_apm_rio_maniqui`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_rio_maniqui`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_rio_maniqui)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.067776, -15.756375, -66.397526, -15.071286]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_rio_maniqui/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_rio_maniqui) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_rio_maniqui`).
[^metadata]: Metadatos de geonode:mmaya_apm_rio_maniqui en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_rio_maniqui/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_rio_maniqui/datapackage.json`).
