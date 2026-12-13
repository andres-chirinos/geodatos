---
type: "Dataset"
title: "Feria Doble Aguinaldo Ciudad de Sucre, Bolivia (2019)"
description: "Información geoespacial de la localización de la feria del \"Doble Aguinaldo\" en la ciudad de Sucre, ubicada en ex Hotel Municipal de la avenida Venezuela esquina final avenida del Maestro, el tiempo de duración de la feria comienza el 17 al 20 de enero del presente año, participaran 40 empresas, en…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_feria_dobleaguinaldo_sucre012019_4e8018fc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_feria_dobleaguinaldo_sucre012019_4e8018fc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/metadata.json"
    title: "Metadatos de geonode:feria_dobleaguinaldo_sucre012019_4e8018fc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Feria Doble Aguinaldo Ciudad de Sucre, Bolivia (2019)"
    alt_label:
      - "geonode:feria_dobleaguinaldo_sucre012019_4e8018fc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_feria_dobleaguinaldo_sucre012019_4e8018fc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3259
      sha256: "a5ca2079475a6a6de002ac2cd586bf385afb1134b36950258bbe8c88c48bf1c6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 789
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16769
      sha256: "be42313bb56272f890a930d76f3b59d090ac7bfffcf45ac16b22cc655e452486"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.263287, -19.041152, -65.262979, -19.04088]
---

# Feria Doble Aguinaldo Ciudad de Sucre, Bolivia (2019)

Información geoespacial de la localización de la feria del "Doble Aguinaldo" en la ciudad de Sucre, ubicada en ex Hotel Municipal de la avenida Venezuela esquina final avenida del Maestro, el tiempo de duración de la feria comienza el 17 al 20 de enero del presente año, participaran 40 empresas, en los rubros de alimentos y textiles, además de carpintería en madera y en aluminio, manualidades y productos de limpieza. Estas empresas ofrecerán sus productos a servidores públicos y trabajadores que se favorecieron con el 15% del beneficio "Esfuerzo por Bolivia". Dato obtenido del Ministerio de Desarrollo Productivo y Economía Plural a fecha 18 de enero.

## Ficha técnica

- **Capa original:** `geonode:feria_dobleaguinaldo_sucre012019_4e8018fc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_feria_dobleaguinaldo_sucre012019_4e8018fc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_feria_dobleaguinaldo_sucre012019_4e8018fc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.263287, -19.041152, -65.262979, -19.04088]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_feria_dobleaguinaldo_sucre012019_4e8018fc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_feria_dobleaguinaldo_sucre012019_4e8018fc`).
[^metadata]: Metadatos de geonode:feria_dobleaguinaldo_sucre012019_4e8018fc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_dobleaguinaldo_sucre012019_4e8018fc/datapackage.json`).
