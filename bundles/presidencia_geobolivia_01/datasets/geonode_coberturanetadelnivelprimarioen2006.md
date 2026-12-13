---
type: "Dataset"
title: "Cobertura neta del nivel primario (en %) Bolivia_ 2006"
description: "Este mapa representa en porcentaje la tasa de cobertura y culminación de educación del nivel primario, definida en base a la cobertura neta de población entre 6 y 13 años matriculada en el nivel primario. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como r…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coberturanetadelnivelprimarioen2006"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_coberturanetadelnivelprimarioen2006)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturanetadelnivelprimarioen2006/metadata.json"
    title: "Metadatos de geonode:coberturanetadelnivelprimarioen2006 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturanetadelnivelprimarioen2006/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura neta del nivel primario (en %) Bolivia_ 2006"
    alt_label:
      - "geonode:coberturanetadelnivelprimarioen2006"
      - "geodatosbolivia_presidencia_geobolivia_geonode_coberturanetadelnivelprimarioen2006"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coberturanetadelnivelprimarioen2006/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9530533
      sha256: "6eaf503f341153b58a599e3f5eda9de7db815ee1b07aec0ebb17e0774b609c3a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coberturanetadelnivelprimarioen2006/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24555725
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coberturanetadelnivelprimarioen2006/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturanetadelnivelprimarioen2006/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturanetadelnivelprimarioen2006/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturanetadelnivelprimarioen2006/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Cobertura neta del nivel primario (en %) Bolivia_ 2006

Este mapa representa en porcentaje la tasa de cobertura y culminación de educación del nivel primario, definida en base a la cobertura neta de población entre 6 y 13 años matriculada en el nivel primario. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del Sistema de Información Educativa (Ministerio de Educación y Culturas) y proyecciones (Instituto Nacional de Estadística).

## Ficha técnica

- **Capa original:** `geonode:coberturanetadelnivelprimarioen2006`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_coberturanetadelnivelprimarioen2006`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coberturanetadelnivelprimarioen2006)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturanetadelnivelprimarioen2006/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_coberturanetadelnivelprimarioen2006) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coberturanetadelnivelprimarioen2006`).
[^metadata]: Metadatos de geonode:coberturanetadelnivelprimarioen2006 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturanetadelnivelprimarioen2006/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturanetadelnivelprimarioen2006/datapackage.json`).
