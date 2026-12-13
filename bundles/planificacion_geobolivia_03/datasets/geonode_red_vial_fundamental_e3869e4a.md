---
type: "Dataset"
title: "Red vial fundamental de Bolivia (2012)"
description: "Dato de las carreteras que conforman la RVF (Red Vial Fundamental), lo que esta bajo responsabilidad de la Administradora Boliviana de Carreteras ABC . Tomar en cuenta que existen dos niveles debajo de la RVF que son las Redes departamentales y las Redes Municipales según el decreto supremo 25134,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_e3869e4a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_e3869e4a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_e3869e4a/metadata.json"
    title: "Metadatos de geonode:red_vial_fundamental_e3869e4a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_e3869e4a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red vial fundamental de Bolivia (2012)"
    alt_label:
      - "geonode:red_vial_fundamental_e3869e4a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_e3869e4a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_e3869e4a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14011683
      sha256: "71801955d59de85851a908f2f080ee5649b2f2f93dddb343f20987f92c279a50"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_e3869e4a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35974077
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_e3869e4a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 621002
      sha256: "a85eb7b02adf9161f2b7ce4a8b9fe74ba84d53d0291e5eeb80bf8d5928d48473"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_e3869e4a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_e3869e4a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_e3869e4a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594696, -22.730693, -57.708095, -10.808343]
---

# Red vial fundamental de Bolivia (2012)

Dato de las carreteras que conforman la RVF (Red Vial Fundamental), lo que esta bajo responsabilidad de la Administradora Boliviana de Carreteras ABC . Tomar en cuenta que existen dos niveles debajo de la RVF que son las Redes departamentales y las Redes Municipales según el decreto supremo 25134, los cuales no se los toma en cuenta. Una carretera o ruta es una vía de dominio y uso público, proyectada y construida fundamentalmente para la circulación de vehículos automóviles. Las carreteras se distinguen de un simple camino porque están especialmente concebidas para la circulación de vehículos de transporte.

## Ficha técnica

- **Capa original:** `geonode:red_vial_fundamental_e3869e4a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_e3869e4a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_e3869e4a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 561
- **Extensión WGS84:** `[-69.594696, -22.730693, -57.708095, -10.808343]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_e3869e4a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_e3869e4a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_fundamental_e3869e4a`).
[^metadata]: Metadatos de geonode:red_vial_fundamental_e3869e4a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_e3869e4a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_fundamental_e3869e4a/datapackage.json`).
