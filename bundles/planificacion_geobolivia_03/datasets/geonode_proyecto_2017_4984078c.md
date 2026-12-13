---
type: "Dataset"
title: "Proyectos Cofinanciados gestión 2017 FONADIN, Bolivia"
description: "Esta cobertura geográfica muestra la localización referencial de los proyectos cofinanciados y ejecutados por el FONADIN durante la gestión 2017, corresponde a 88 proyectos que se hallan en el territorio nacional. La ubicación de los proyectos productivos hace referencia a la comunidad mas represen…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_2017_4984078c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyecto_2017_4984078c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_2017_4984078c/metadata.json"
    title: "Metadatos de geonode:proyecto_2017_4984078c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_2017_4984078c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Cofinanciados gestión 2017 FONADIN, Bolivia"
    alt_label:
      - "geonode:proyecto_2017_4984078c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyecto_2017_4984078c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_2017_4984078c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15166
      sha256: "10b86e89cd90a055ecbe3121e50c8e82676140956145c8721c772d41b82b07d6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_2017_4984078c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51349
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_2017_4984078c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35134
      sha256: "0d8ce126a1634570120b1bd67b04063589a33916760f2a464af890b49f1898c4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_2017_4984078c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_2017_4984078c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_2017_4984078c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.754893, -18.769541, -64.230844, -15.581341]
---

# Proyectos Cofinanciados gestión 2017 FONADIN, Bolivia

Esta cobertura geográfica muestra la localización referencial de los proyectos cofinanciados y ejecutados por el FONADIN durante la gestión 2017, corresponde a 88 proyectos que se hallan en el territorio nacional. La ubicación de los proyectos productivos hace referencia a la comunidad mas representativa o con mas beneficiarios. Información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN).

## Ficha técnica

- **Capa original:** `geonode:proyecto_2017_4984078c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyecto_2017_4984078c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_2017_4984078c)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 88
- **Extensión WGS84:** `[-67.754893, -18.769541, -64.230844, -15.581341]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_2017_4984078c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyecto_2017_4984078c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_2017_4984078c`).
[^metadata]: Metadatos de geonode:proyecto_2017_4984078c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_2017_4984078c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_2017_4984078c/datapackage.json`).
