---
type: "Dataset"
title: "Mapa de sitios de colecta de mamiferos en el departamento de Santa Cruz, Bolivia (2011)"
description: "Este mapa representa la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de mamíferos (nombre científico y nombre local). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectamamiferos_f5233e03"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_colectamamiferos_f5233e03)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectamamiferos_f5233e03/metadata.json"
    title: "Metadatos de geonode:colectamamiferos_f5233e03 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectamamiferos_f5233e03/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de sitios de colecta de mamiferos en el departamento de Santa Cruz, Bolivia (2011)"
    alt_label:
      - "geonode:colectamamiferos_f5233e03"
      - "geodatosbolivia_planificacion_geobolivia_geonode_colectamamiferos_f5233e03"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectamamiferos_f5233e03/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 73032
      sha256: "49101c414834a873bbceb38e2fe85bb84762055451ad1381fc4af7d82b21040c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectamamiferos_f5233e03/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2084068
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectamamiferos_f5233e03/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33662
      sha256: "db85402a698b3d27c6ff7c5bdc8535595cbd1af1936e4f776067a2e7fb732fe0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectamamiferos_f5233e03/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectamamiferos_f5233e03/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectamamiferos_f5233e03/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.78328, -20.22028, -57.85, -13.55128]
---

# Mapa de sitios de colecta de mamiferos en el departamento de Santa Cruz, Bolivia (2011)

Este mapa representa la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de mamíferos (nombre científico y nombre local). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:colectamamiferos_f5233e03`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_colectamamiferos_f5233e03`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectamamiferos_f5233e03)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3945
- **Extensión WGS84:** `[-64.78328, -20.22028, -57.85, -13.55128]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectamamiferos_f5233e03/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_colectamamiferos_f5233e03) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectamamiferos_f5233e03`).
[^metadata]: Metadatos de geonode:colectamamiferos_f5233e03 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectamamiferos_f5233e03/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectamamiferos_f5233e03/datapackage.json`).
