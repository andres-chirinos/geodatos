---
type: "Dataset"
title: "Áreas de contrato petrolíferas en el departamento de Tarija (2012)"
description: "Información geoespacial de las áreas de contrato, que YPFB otorga a las empresas petroleras para su explotación, en las ciudades de Yacuiba, Caraparí, Palos Blancos y Puerto Margarita, del departamento de Tarija. elaborada por el Ministerio de Hidrocarburos y Energía por medio del proyecto \"Evaluac…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areascontrato_051f327e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areascontrato_051f327e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areascontrato_051f327e/metadata.json"
    title: "Metadatos de geonode:areascontrato_051f327e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areascontrato_051f327e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de contrato petrolíferas en el departamento de Tarija (2012)"
    alt_label:
      - "geonode:areascontrato_051f327e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areascontrato_051f327e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areascontrato_051f327e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5202
      sha256: "f2c3f4d44c771aa869c1378131466e1e8622c160c4b0b9650869c14c3a80008f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areascontrato_051f327e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7579
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areascontrato_051f327e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22881
      sha256: "ca7a0e5068acd3953a7aa4b0c5025a10a24c5676b521f10f102eff4a40e4c6fe"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areascontrato_051f327e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areascontrato_051f327e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areascontrato_051f327e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.920292, -22.0, -63.336758, -21.001837]
---

# Áreas de contrato petrolíferas en el departamento de Tarija (2012)

Información geoespacial de las áreas de contrato, que YPFB otorga a las empresas petroleras para su explotación, en las ciudades de Yacuiba, Caraparí, Palos Blancos y Puerto Margarita, del departamento de Tarija. elaborada por el Ministerio de Hidrocarburos y Energía por medio del proyecto "Evaluación Ambiental Estratégica en Bolivia" que realizó la recopilación de información geográfica de fuentes primarias (SERNAP, INRA, ABT, etc) y otras fuentes secundarias (instituciones públicas y privadas), a escala 1:500000 en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:areascontrato_051f327e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areascontrato_051f327e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areascontrato_051f327e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-63.920292, -22.0, -63.336758, -21.001837]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areascontrato_051f327e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areascontrato_051f327e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areascontrato_051f327e`).
[^metadata]: Metadatos de geonode:areascontrato_051f327e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areascontrato_051f327e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areascontrato_051f327e/datapackage.json`).
