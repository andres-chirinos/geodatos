---
type: "Dataset"
title: "Mapa de áreas de contrato petrolíferas en el departamento de Tarija_ 2012"
description: "Este mapa muestra la distribución espacial de las áreas de contrato, que YPFB otorga a las empresas petroleras para su explotación, en las ciudades de Yacuiba, Caraparí, Palos Blancos y Puerto Margarita, del departamento de Tarija. elaborada por el Ministerio de Hidrocarburos y Energía por medio de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areascontrato"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areascontrato)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areascontrato/metadata.json"
    title: "Metadatos de geonode:areascontrato en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areascontrato/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas de contrato petrolíferas en el departamento de Tarija_ 2012"
    alt_label:
      - "geonode:areascontrato"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areascontrato"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areascontrato/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5480
      sha256: "fafc35683e3720efa6a31ad95bd02d18530793e146e7c5e54a3abed0635ef09c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areascontrato/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7539
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areascontrato/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22881
      sha256: "ca7a0e5068acd3953a7aa4b0c5025a10a24c5676b521f10f102eff4a40e4c6fe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areascontrato/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areascontrato/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areascontrato/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.920292, -22.0, -63.336758, -21.001837]
---

# Mapa de áreas de contrato petrolíferas en el departamento de Tarija_ 2012

Este mapa muestra la distribución espacial de las áreas de contrato, que YPFB otorga a las empresas petroleras para su explotación, en las ciudades de Yacuiba, Caraparí, Palos Blancos y Puerto Margarita, del departamento de Tarija. elaborada por el Ministerio de Hidrocarburos y Energía por medio del proyecto "Evaluación Ambiental Estratégica en Bolivia" que realizó la recopilación de información geográfica de fuentes primarias (SERNAP, INRA, ABT, etc) y otras fuentes secundarias (instituciones públicas y privadas), a escala 1:500000 en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:areascontrato`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areascontrato`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areascontrato)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-63.920292, -22.0, -63.336758, -21.001837]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areascontrato/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areascontrato) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areascontrato`).
[^metadata]: Metadatos de geonode:areascontrato en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areascontrato/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areascontrato/datapackage.json`).
