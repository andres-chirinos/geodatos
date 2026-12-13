---
type: "Dataset"
title: "Ubicación de pesaje julio (2020)"
description: "Información geoespacial de las ubicaciones de pesaje que se encuentran actualmente en funcionamiento en Bolivia al mes Julio-2020. Muestra también el sistema de cobro en cada estación. Información obtenida de Vías Bolivia Administradora de Rodaje y Pesaje."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_est_de_pesaje_2020_48225c4c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_est_de_pesaje_2020_48225c4c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_pesaje_2020_48225c4c/metadata.json"
    title: "Metadatos de geonode:est_de_pesaje_2020_48225c4c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_pesaje_2020_48225c4c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de pesaje julio (2020)"
    alt_label:
      - "geonode:est_de_pesaje_2020_48225c4c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_est_de_pesaje_2020_48225c4c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_est_de_pesaje_2020_48225c4c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3982
      sha256: "fb7ab96af1e0108ca2a6d083a7e8cb6d518cc4a47431a24da6d703a67d24560c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_est_de_pesaje_2020_48225c4c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5628
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_est_de_pesaje_2020_48225c4c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23371
      sha256: "f3eb05d102b803beab440a184e4374d16e78af6769484cc3cad368666b41e22f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_pesaje_2020_48225c4c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_pesaje_2020_48225c4c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_pesaje_2020_48225c4c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.82694, -22.024001, -60.782671, -14.453715]
---

# Ubicación de pesaje julio (2020)

Información geoespacial de las ubicaciones de pesaje que se encuentran actualmente en funcionamiento en Bolivia al mes Julio-2020. Muestra también el sistema de cobro en cada estación. Información obtenida de Vías Bolivia Administradora de Rodaje y Pesaje.

## Ficha técnica

- **Capa original:** `geonode:est_de_pesaje_2020_48225c4c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_est_de_pesaje_2020_48225c4c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_est_de_pesaje_2020_48225c4c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-68.82694, -22.024001, -60.782671, -14.453715]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_pesaje_2020_48225c4c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_est_de_pesaje_2020_48225c4c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_est_de_pesaje_2020_48225c4c`).
[^metadata]: Metadatos de geonode:est_de_pesaje_2020_48225c4c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_pesaje_2020_48225c4c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_pesaje_2020_48225c4c/datapackage.json`).
