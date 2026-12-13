---
type: "Dataset"
title: "Cementerios del Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y características de los Cementerios del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Fuente Altas Geográfico del Municipio de El Alto presentado el año…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cementerio_5c12e331"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_cementerio_5c12e331)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cementerio_5c12e331/metadata.json"
    title: "Metadatos de geonode:elalto_cementerio_5c12e331 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cementerio_5c12e331/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cementerios del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_cementerio_5c12e331"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_cementerio_5c12e331"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cementerio_5c12e331/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5826
      sha256: "fccd5c7672d4728799d30a834bc6a3b9ac3e86c0f49c96b063bf816e8d91d7d9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cementerio_5c12e331/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6083
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cementerio_5c12e331/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20822
      sha256: "c267c98a96113d2270444588f37a6c0a87c78d60d76651756a374c4875e72109"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cementerio_5c12e331/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cementerio_5c12e331/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cementerio_5c12e331/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250373, -16.530854, -68.164234, -16.49097]
---

# Cementerios del Municipio El Alto (2015)

La información geográfica muestra la ubicación y características de los Cementerios del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Fuente Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_cementerio_5c12e331`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_cementerio_5c12e331`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cementerio_5c12e331)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.250373, -16.530854, -68.164234, -16.49097]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cementerio_5c12e331/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_cementerio_5c12e331) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_cementerio_5c12e331`).
[^metadata]: Metadatos de geonode:elalto_cementerio_5c12e331 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cementerio_5c12e331/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_cementerio_5c12e331/datapackage.json`).
