---
type: "Dataset"
title: "Regiones del Departamento de Chuquisaca, Bolivia (2018)"
description: "Información geoespacial de las 4 regiones del Departamento de Chuquisaca que son: Chaco, Cintis, Centro y Norte, conformada por 29 Gobiernos Municipales. Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_chuquisaca_region_f67cfa6e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_chuquisaca_region_f67cfa6e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chuquisaca_region_f67cfa6e/metadata.json"
    title: "Metadatos de geonode:chuquisaca_region_f67cfa6e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chuquisaca_region_f67cfa6e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Regiones del Departamento de Chuquisaca, Bolivia (2018)"
    alt_label:
      - "geonode:chuquisaca_region_f67cfa6e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_chuquisaca_region_f67cfa6e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_chuquisaca_region_f67cfa6e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 499334
      sha256: "c15b1cbd2a9992ad176cc9ea058c443f84a47b0a798ebeab5667d15983d9a4e4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_chuquisaca_region_f67cfa6e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1100761
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_chuquisaca_region_f67cfa6e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87884
      sha256: "03e4cb2d4d2aa8ff7327de2b402e25e05957718ecc80380eb80d69c7803bfe69"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chuquisaca_region_f67cfa6e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chuquisaca_region_f67cfa6e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chuquisaca_region_f67cfa6e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.695564, -21.517323, -62.179371, -18.347009]
---

# Regiones del Departamento de Chuquisaca, Bolivia (2018)

Información geoespacial de las 4 regiones del Departamento de Chuquisaca que son: Chaco, Cintis, Centro y Norte, conformada por 29 Gobiernos Municipales. Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus diferentes especies de flora y fauna. Dato obtenido de la Asociación de Gobiernos Autónomos Municipales de Chuquisaca (AMDECH) a julio 2018.

## Ficha técnica

- **Capa original:** `geonode:chuquisaca_region_f67cfa6e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_chuquisaca_region_f67cfa6e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_chuquisaca_region_f67cfa6e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.695564, -21.517323, -62.179371, -18.347009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chuquisaca_region_f67cfa6e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_chuquisaca_region_f67cfa6e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_chuquisaca_region_f67cfa6e`).
[^metadata]: Metadatos de geonode:chuquisaca_region_f67cfa6e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chuquisaca_region_f67cfa6e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chuquisaca_region_f67cfa6e/datapackage.json`).
