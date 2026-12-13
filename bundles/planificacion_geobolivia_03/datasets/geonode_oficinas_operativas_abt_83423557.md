---
type: "Dataset"
title: "Localización de Oficinas Operativas de la ABT Bolivia (2017)"
description: "Información gegoespacial de la localización de las oficinas operativas que tiene la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) en el territorio nacional, como ser: Dirección Departamental, Unidad Operativa de Bosques y Tierra, dato obtenido de la ABT."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_operativas_abt_83423557"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficinas_operativas_abt_83423557)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_operativas_abt_83423557/metadata.json"
    title: "Metadatos de geonode:oficinas_operativas_abt_83423557 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_operativas_abt_83423557/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Oficinas Operativas de la ABT Bolivia (2017)"
    alt_label:
      - "geonode:oficinas_operativas_abt_83423557"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oficinas_operativas_abt_83423557"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_operativas_abt_83423557/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6205
      sha256: "3867ccf661dca6ff2e36f944234ea8859d9283b24c8b28be5014956bf47c7f14"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_operativas_abt_83423557/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16339
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_operativas_abt_83423557/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26009
      sha256: "662a2e8852c6b56043f0d85a5fa042e32d331ceba4d776dee0d1f96c276bd56a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_operativas_abt_83423557/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_operativas_abt_83423557/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_operativas_abt_83423557/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.962091, -22.170423, -57.792651, -10.821764]
---

# Localización de Oficinas Operativas de la ABT Bolivia (2017)

Información gegoespacial de la localización de las oficinas operativas que tiene la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) en el territorio nacional, como ser: Dirección Departamental, Unidad Operativa de Bosques y Tierra, dato obtenido de la ABT.

## Ficha técnica

- **Capa original:** `geonode:oficinas_operativas_abt_83423557`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oficinas_operativas_abt_83423557`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_operativas_abt_83423557)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-68.962091, -22.170423, -57.792651, -10.821764]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_operativas_abt_83423557/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficinas_operativas_abt_83423557) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_operativas_abt_83423557`).
[^metadata]: Metadatos de geonode:oficinas_operativas_abt_83423557 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_operativas_abt_83423557/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_operativas_abt_83423557/datapackage.json`).
