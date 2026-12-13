---
type: "Dataset"
title: "Localización de Oficinas del Instituto Nacional de Reforma Agraria (INRA) Bolivia. (2017)"
description: "Información geoespacial de la localización las oficinas departamentales, nacional y otras del Instituto Nacional de Reforma Agraria (INRA) en el territorio nacional. El Instituto Nacional de Reforma Agraria INRA es una entidad pública descentralizada del Ministerio de Desarrollo Rural y Tierras, co…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_acb38155"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_acb38155)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_acb38155/metadata.json"
    title: "Metadatos de geonode:oficina_inra2017_acb38155 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_acb38155/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Oficinas del Instituto Nacional de Reforma Agraria (INRA) Bolivia. (2017)"
    alt_label:
      - "geonode:oficina_inra2017_acb38155"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_acb38155"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_acb38155/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4596
      sha256: "fbaff0a4607a24ab884db7b24155c76fec1f8f69e9b93203426bab30a5e19f4a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_acb38155/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4828
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_acb38155/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19837
      sha256: "99dc672e2896df73e8fb36a3979a7a069d57a72dbb8cb4001d8907330af3b8bb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_acb38155/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_acb38155/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_acb38155/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.7635, -21.536, -63.1694, -11.024]
---

# Localización de Oficinas del Instituto Nacional de Reforma Agraria (INRA) Bolivia. (2017)

Información geoespacial de la localización las oficinas departamentales, nacional y otras del Instituto Nacional de Reforma Agraria (INRA) en el territorio nacional. El Instituto Nacional de Reforma Agraria INRA es una entidad pública descentralizada del Ministerio de Desarrollo Rural y Tierras, con jurisdicción nacional, personalidad jurídica y patrimonio propio. Es el órgano técnico - ejecutivo encargado de dirigir, coordinar y ejecutar las políticas establecidas por el Servicio Nacional de Reforma Agraria (Art. 17 de la Ley No 1715). Es el organismo responsable de planificar, ejecutar y consolidar el proceso de reforma agraria en el país. Datos actualizados agosto del año 2017.

## Ficha técnica

- **Capa original:** `geonode:oficina_inra2017_acb38155`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_acb38155`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_acb38155)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.7635, -21.536, -63.1694, -11.024]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_acb38155/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_acb38155) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_acb38155`).
[^metadata]: Metadatos de geonode:oficina_inra2017_acb38155 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_acb38155/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_acb38155/datapackage.json`).
