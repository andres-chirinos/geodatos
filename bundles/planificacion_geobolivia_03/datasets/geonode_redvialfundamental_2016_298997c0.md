---
type: "Dataset"
title: "Red Vial Fundamental de Bolivia (2016)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redvialfundamental_2016_298997c0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redvialfundamental_2016_298997c0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redvialfundamental_2016_298997c0/metadata.json"
    title: "Metadatos de geonode:redvialfundamental_2016_298997c0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redvialfundamental_2016_298997c0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental de Bolivia (2016)"
    alt_label:
      - "geonode:redvialfundamental_2016_298997c0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_redvialfundamental_2016_298997c0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redvialfundamental_2016_298997c0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4948816
      sha256: "fdcd29cc941ecd21a8cb555dce1b1b30206ca60e24e6cdee6343f05f37a6fd7d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redvialfundamental_2016_298997c0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11386255
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redvialfundamental_2016_298997c0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 373641
      sha256: "6938fb535c51f71e6961eaf1e2393c09d2ed6cb9d933c9376628a3bd968f817b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redvialfundamental_2016_298997c0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redvialfundamental_2016_298997c0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redvialfundamental_2016_298997c0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594858, -22.735425, -57.707988, -10.808227]
---

# Red Vial Fundamental de Bolivia (2016)

Dato de las carreteras que conforman la RVF (Red Vial Fundamental), lo que esta bajo responsabilidad de la Administradora Boliviana de Carreteras ABC . Tomar en cuenta que existen dos niveles debajo de la RVF que son las Redes departamentales y las Redes Municipales según el decreto supremo 25134, los cuales no se los toma en cuenta. Una carretera o ruta es una vía de dominio y uso público, proyectada y construida fundamentalmente para la circulación de vehículos automóviles. Las carreteras se distinguen de un simple camino porque están especialmente concebidas para la circulación de vehículos de transporte.

## Ficha técnica

- **Capa original:** `geonode:redvialfundamental_2016_298997c0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_redvialfundamental_2016_298997c0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redvialfundamental_2016_298997c0)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 296
- **Extensión WGS84:** `[-69.594858, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redvialfundamental_2016_298997c0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redvialfundamental_2016_298997c0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redvialfundamental_2016_298997c0`).
[^metadata]: Metadatos de geonode:redvialfundamental_2016_298997c0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redvialfundamental_2016_298997c0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redvialfundamental_2016_298997c0/datapackage.json`).
