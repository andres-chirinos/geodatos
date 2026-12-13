---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacani - Municipios, Bolivia"
description: "Información geoespacial de los municipios que conforman la cuenca del río Yapacani. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioyapacani_municipios_f49de692"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crioyapacani_municipios_f49de692)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioyapacani_municipios_f49de692/metadata.json"
    title: "Metadatos de geonode:crioyapacani_municipios_f49de692 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioyapacani_municipios_f49de692/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacani - Municipios, Bolivia"
    alt_label:
      - "geonode:crioyapacani_municipios_f49de692"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crioyapacani_municipios_f49de692"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioyapacani_municipios_f49de692/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 714061
      sha256: "c5fa9bbfe0ea8d31c5317535a3c999bb927999ed89db4e79ff45125a9654b5dd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioyapacani_municipios_f49de692/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1928906
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioyapacani_municipios_f49de692/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 147602
      sha256: "41dba00ffac14b1831f0653ed81a20f6ddf0768da14b3af8b012d4a91c723966"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioyapacani_municipios_f49de692/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioyapacani_municipios_f49de692/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioyapacani_municipios_f49de692/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.842758, -19.184727, -63.195713, -15.802008]
---

# Plan Director Cuenca Río Yapacani - Municipios, Bolivia

Información geoespacial de los municipios que conforman la cuenca del río Yapacani. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioyapacani_municipios_f49de692`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crioyapacani_municipios_f49de692`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioyapacani_municipios_f49de692)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-64.842758, -19.184727, -63.195713, -15.802008]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioyapacani_municipios_f49de692/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crioyapacani_municipios_f49de692) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioyapacani_municipios_f49de692`).
[^metadata]: Metadatos de geonode:crioyapacani_municipios_f49de692 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioyapacani_municipios_f49de692/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioyapacani_municipios_f49de692/datapackage.json`).
