---
type: "Dataset"
title: "Áreas protegidas municipales en Bolivia (2002)"
description: "Información geoespacial de la distribución geográfica de las diferentes áreas protegidas municipales que son recursos naturales y rasgos culturales de una región determinada, delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversidad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aps_municipales_03d06eaa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aps_municipales_03d06eaa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_municipales_03d06eaa/metadata.json"
    title: "Metadatos de geonode:aps_municipales_03d06eaa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_municipales_03d06eaa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas protegidas municipales en Bolivia (2002)"
    alt_label:
      - "geonode:aps_municipales_03d06eaa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aps_municipales_03d06eaa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aps_municipales_03d06eaa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 100600
      sha256: "838b9a16e4aced233d4e0989586e1ab0d51293ca14e751217c0c43f66f8dd09a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aps_municipales_03d06eaa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 260002
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aps_municipales_03d06eaa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31595
      sha256: "93be0da1e8c3961fa08a2b39fd55ab30f8a80417414df2e0b496c5e0a0f8bcfc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_municipales_03d06eaa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_municipales_03d06eaa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_municipales_03d06eaa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.783125, -20.455687, -59.740255, -13.278437]
---

# Áreas protegidas municipales en Bolivia (2002)

Información geoespacial de la distribución geográfica de las diferentes áreas protegidas municipales que son recursos naturales y rasgos culturales de una región determinada, delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversidad y de los recursos naturales y culturales asociados, declaradas bajo protección del Estado por norma. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:aps_municipales_03d06eaa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aps_municipales_03d06eaa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aps_municipales_03d06eaa)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-68.783125, -20.455687, -59.740255, -13.278437]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_municipales_03d06eaa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aps_municipales_03d06eaa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aps_municipales_03d06eaa`).
[^metadata]: Metadatos de geonode:aps_municipales_03d06eaa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_municipales_03d06eaa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_municipales_03d06eaa/datapackage.json`).
