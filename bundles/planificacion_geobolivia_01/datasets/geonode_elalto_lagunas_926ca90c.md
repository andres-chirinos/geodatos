---
type: "Dataset"
title: "Lagunas del Municipio El Alto (2015)"
description: "La información geográfica de los lagos y lagunas del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM 19 Sur, a escala 1: 15000, obtenida del Servicio Nacional de Hidrografía Naval año 2012. Información obtenida del Atlas Geográfico del Municipio de El Alto gestión 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_lagunas_926ca90c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_lagunas_926ca90c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_lagunas_926ca90c/metadata.json"
    title: "Metadatos de geonode:elalto_lagunas_926ca90c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_lagunas_926ca90c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lagunas del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_lagunas_926ca90c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_lagunas_926ca90c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_lagunas_926ca90c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10284
      sha256: "705ae92728fc96ea32d0afd3b5a6d47ad2cb7d2913019529f47548458a932cf7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_lagunas_926ca90c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25061
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_lagunas_926ca90c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25140
      sha256: "5010d23e05df803482765240da94584d73b0407b0c703f5ee8e8389c48e174f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_lagunas_926ca90c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_lagunas_926ca90c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_lagunas_926ca90c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.303439, -16.532728, -68.139653, -16.338195]
---

# Lagunas del Municipio El Alto (2015)

La información geográfica de los lagos y lagunas del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM 19 Sur, a escala 1: 15000, obtenida del Servicio Nacional de Hidrografía Naval año 2012. Información obtenida del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_lagunas_926ca90c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_lagunas_926ca90c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_lagunas_926ca90c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-68.303439, -16.532728, -68.139653, -16.338195]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_lagunas_926ca90c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_lagunas_926ca90c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_lagunas_926ca90c`).
[^metadata]: Metadatos de geonode:elalto_lagunas_926ca90c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_lagunas_926ca90c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_lagunas_926ca90c/datapackage.json`).
