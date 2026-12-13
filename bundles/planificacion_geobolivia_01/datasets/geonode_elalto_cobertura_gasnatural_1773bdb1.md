---
type: "Dataset"
title: "Cobertura de Gas Natural del Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y características de la Cobertura de Gas Natural del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Muni…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cobertura_gasnatural_1773bdb1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_cobertura_gasnatural_1773bdb1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cobertura_gasnatural_1773bdb1/metadata.json"
    title: "Metadatos de geonode:elalto_cobertura_gasnatural_1773bdb1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cobertura_gasnatural_1773bdb1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de Gas Natural del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_cobertura_gasnatural_1773bdb1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_cobertura_gasnatural_1773bdb1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cobertura_gasnatural_1773bdb1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23925
      sha256: "a40ece7d24cf1c8bbb7a190e57a1aa34c46a3c4a307f591e038c55382bffa91d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cobertura_gasnatural_1773bdb1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63429
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cobertura_gasnatural_1773bdb1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52603
      sha256: "beb18a4564f2f0ee3b3c4d6923f5160d4ccefcc72defbeea72564c905f36d093"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cobertura_gasnatural_1773bdb1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cobertura_gasnatural_1773bdb1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cobertura_gasnatural_1773bdb1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.285248, -16.634555, -68.144908, -16.44843]
---

# Cobertura de Gas Natural del Municipio El Alto (2015)

La información geográfica muestra la ubicación y características de la Cobertura de Gas Natural del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_cobertura_gasnatural_1773bdb1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_cobertura_gasnatural_1773bdb1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cobertura_gasnatural_1773bdb1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.285248, -16.634555, -68.144908, -16.44843]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cobertura_gasnatural_1773bdb1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_cobertura_gasnatural_1773bdb1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cobertura_gasnatural_1773bdb1`).
[^metadata]: Metadatos de geonode:elalto_cobertura_gasnatural_1773bdb1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cobertura_gasnatural_1773bdb1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cobertura_gasnatural_1773bdb1/datapackage.json`).
