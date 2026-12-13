---
type: "Dataset"
title: "Áreas de operación del sistema eléctrico en Bolivia (2016)"
description: "Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia. Elaborado por la Autoridad de fiscalización y control de electricidad (…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_operacion_empresas_5f394d2c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_area_operacion_empresas_5f394d2c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_operacion_empresas_5f394d2c/metadata.json"
    title: "Metadatos de geonode:area_operacion_empresas_5f394d2c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_operacion_empresas_5f394d2c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de operación del sistema eléctrico en Bolivia (2016)"
    alt_label:
      - "geonode:area_operacion_empresas_5f394d2c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_area_operacion_empresas_5f394d2c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_operacion_empresas_5f394d2c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2702520
      sha256: "c0a0cc75c8bd7d12db6ec1eb271812ff42d6c2030a4ff197e07cc43c54dcda6c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_operacion_empresas_5f394d2c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5880015
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_operacion_empresas_5f394d2c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 766441
      sha256: "b5fa8ca668be13ac2fe1dda424af375d595ca524a0a0c48ce5217710e6832547"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_operacion_empresas_5f394d2c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_operacion_empresas_5f394d2c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_operacion_empresas_5f394d2c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.537162, -22.870911, -57.703729, -10.535081]
---

# Áreas de operación del sistema eléctrico en Bolivia (2016)

Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo del año 2016 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:area_operacion_empresas_5f394d2c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_area_operacion_empresas_5f394d2c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_operacion_empresas_5f394d2c)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 202
- **Extensión WGS84:** `[-69.537162, -22.870911, -57.703729, -10.535081]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_operacion_empresas_5f394d2c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_area_operacion_empresas_5f394d2c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_operacion_empresas_5f394d2c`).
[^metadata]: Metadatos de geonode:area_operacion_empresas_5f394d2c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_operacion_empresas_5f394d2c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_operacion_empresas_5f394d2c/datapackage.json`).
