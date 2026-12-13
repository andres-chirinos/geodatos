---
type: "Dataset"
title: "Manzanos Ciudad El Alto Departamento La Paz (2012)"
description: "La presente cobertura nos muestra los manzanos de la ciudad de El Alto elaborado por el Instituto Nacional de Estadística en la gestión 2012 para el censo, ubicado en el departamento La Paz. Información obtenida del Viceministerio Defensa Civil - VIDECI en fecha 15 de agosto del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_elalto_2012_546f8f29"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manzanas_elalto_2012_546f8f29)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_elalto_2012_546f8f29/metadata.json"
    title: "Metadatos de geonode:manzanas_elalto_2012_546f8f29 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_elalto_2012_546f8f29/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Manzanos Ciudad El Alto Departamento La Paz (2012)"
    alt_label:
      - "geonode:manzanas_elalto_2012_546f8f29"
      - "geodatosbolivia_planificacion_geobolivia_geonode_manzanas_elalto_2012_546f8f29"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_elalto_2012_546f8f29/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9701579
      sha256: "6ebf9a8fa1737317951bf5f9e9ce06503ff6c2ea3ac7e136b1d2a73fedc5295c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_elalto_2012_546f8f29/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29290971
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_elalto_2012_546f8f29/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1806337
      sha256: "9e43ba5e5c57bf21aa4d94178aa7b3c0b6f3fb00fe9549d7fd52ae1a9f79b689"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_elalto_2012_546f8f29/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_elalto_2012_546f8f29/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_elalto_2012_546f8f29/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.319986, -16.636845, -68.128577, -16.445073]
---

# Manzanos Ciudad El Alto Departamento La Paz (2012)

La presente cobertura nos muestra los manzanos de la ciudad de El Alto elaborado por el Instituto Nacional de Estadística en la gestión 2012 para el censo, ubicado en el departamento La Paz. Información obtenida del Viceministerio Defensa Civil - VIDECI en fecha 15 de agosto del 2020.

## Ficha técnica

- **Capa original:** `geonode:manzanas_elalto_2012_546f8f29`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_manzanas_elalto_2012_546f8f29`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_elalto_2012_546f8f29)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17459
- **Extensión WGS84:** `[-68.319986, -16.636845, -68.128577, -16.445073]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_elalto_2012_546f8f29/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manzanas_elalto_2012_546f8f29) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanas_elalto_2012_546f8f29`).
[^metadata]: Metadatos de geonode:manzanas_elalto_2012_546f8f29 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_elalto_2012_546f8f29/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanas_elalto_2012_546f8f29/datapackage.json`).
