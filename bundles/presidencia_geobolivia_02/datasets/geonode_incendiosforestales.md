---
type: "Dataset"
title: "Mapa de incendios forestales en Bolivia_ 2002"
description: "Este mapa representa la distribución espacial de las zonas afectadas por los incendios forestales y hace referencia a los reportes de quemas (chaqueos ) y que se constituyen en un riesgo por la amenaza de incendio para los bosques circundantes y la población rural dispersa o concentrada. Se localiz…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_incendiosforestales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_incendiosforestales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incendiosforestales/metadata.json"
    title: "Metadatos de geonode:incendiosforestales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incendiosforestales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de incendios forestales en Bolivia_ 2002"
    alt_label:
      - "geonode:incendiosforestales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_incendiosforestales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_incendiosforestales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 93768
      sha256: "6bf91471da9473fcee72e4d670c3ad3c08b64aa46001618df0dd7a42edfec6d6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_incendiosforestales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 410337
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_incendiosforestales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51962
      sha256: "108b9dbf3ca6f1bcfe06f376439c967deb8f89c6621b33d75556fb2ab879af6b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incendiosforestales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incendiosforestales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incendiosforestales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.574866, -21.045974, -57.625026, -12.082682]
---

# Mapa de incendios forestales en Bolivia_ 2002

Este mapa representa la distribución espacial de las zonas afectadas por los incendios forestales y hace referencia a los reportes de quemas (chaqueos ) y que se constituyen en un riesgo por la amenaza de incendio para los bosques circundantes y la población rural dispersa o concentrada. Se localiza principalmente en el departamento de Santa Cruz, donde la actividad y presencia antrópica es baja a moderada. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000

## Ficha técnica

- **Capa original:** `geonode:incendiosforestales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_incendiosforestales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_incendiosforestales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1823
- **Extensión WGS84:** `[-68.574866, -21.045974, -57.625026, -12.082682]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incendiosforestales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_incendiosforestales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_incendiosforestales`).
[^metadata]: Metadatos de geonode:incendiosforestales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incendiosforestales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incendiosforestales/datapackage.json`).
