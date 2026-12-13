---
type: "Dataset"
title: "Trazado de la Linea Verde del Tren Metropolitano de Cochabamba"
description: "Trazado de la Linea Verde del Tren Metropolitano de Cochabamba"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineaverde_trenmetrop_b1409dd4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineaverde_trenmetrop_b1409dd4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineaverde_trenmetrop_b1409dd4/metadata.json"
    title: "Metadatos de geonode:lineaverde_trenmetrop_b1409dd4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineaverde_trenmetrop_b1409dd4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Trazado de la Linea Verde del Tren Metropolitano de Cochabamba"
    alt_label:
      - "geonode:lineaverde_trenmetrop_b1409dd4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lineaverde_trenmetrop_b1409dd4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineaverde_trenmetrop_b1409dd4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2818
      sha256: "ab48b1991889a18225fd51d63fd8eecc308585cedafa5ef316ec885911bb6904"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineaverde_trenmetrop_b1409dd4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 978
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineaverde_trenmetrop_b1409dd4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17861
      sha256: "efe74c52fbb3de9aee6cad02443056ab3a4376edb6b65c3e379b568e8aca98d7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineaverde_trenmetrop_b1409dd4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineaverde_trenmetrop_b1409dd4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineaverde_trenmetrop_b1409dd4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.331492, -17.473113, -66.154518, -17.398642]
---

# Trazado de la Linea Verde del Tren Metropolitano de Cochabamba

Trazado de la Linea Verde del Tren Metropolitano de Cochabamba

## Ficha técnica

- **Capa original:** `geonode:lineaverde_trenmetrop_b1409dd4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lineaverde_trenmetrop_b1409dd4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineaverde_trenmetrop_b1409dd4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.331492, -17.473113, -66.154518, -17.398642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineaverde_trenmetrop_b1409dd4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineaverde_trenmetrop_b1409dd4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineaverde_trenmetrop_b1409dd4`).
[^metadata]: Metadatos de geonode:lineaverde_trenmetrop_b1409dd4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineaverde_trenmetrop_b1409dd4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineaverde_trenmetrop_b1409dd4/datapackage.json`).
