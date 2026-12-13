---
type: "Dataset"
title: "Macrodistritos Municipio de La Paz, Bolivia (2020)"
description: "El municipio Nuestra Señora de La Paz se halla dividido, para su administración, en 9 macrodistritos, cada uno de ellos bajo la tuición de una subalcaldía y una autoridad denominada subalcalde, a través de estas entidades se descentralizan algunas actividades administrativas e impositivas. Estos ma…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_macrodistrito_gamlp_2019_0f3732dd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_macrodistrito_gamlp_2019_0f3732dd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistrito_gamlp_2019_0f3732dd/metadata.json"
    title: "Metadatos de geonode:macrodistrito_gamlp_2019_0f3732dd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistrito_gamlp_2019_0f3732dd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Macrodistritos Municipio de La Paz, Bolivia (2020)"
    alt_label:
      - "geonode:macrodistrito_gamlp_2019_0f3732dd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_macrodistrito_gamlp_2019_0f3732dd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_macrodistrito_gamlp_2019_0f3732dd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 109569
      sha256: "4444b30932ef0bbd0dc0865665515a46535ad82731e0ad5451a18e1348bcf7c4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_macrodistrito_gamlp_2019_0f3732dd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 408931
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_macrodistrito_gamlp_2019_0f3732dd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44861
      sha256: "a12f86e0966fcd5aa5df8dd56b1872e9b80eedafbf8ab7a7e3fd48591fe14823"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistrito_gamlp_2019_0f3732dd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistrito_gamlp_2019_0f3732dd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistrito_gamlp_2019_0f3732dd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Macrodistritos Municipio de La Paz, Bolivia (2020)

El municipio Nuestra Señora de La Paz se halla dividido, para su administración, en 9 macrodistritos, cada uno de ellos bajo la tuición de una subalcaldía y una autoridad denominada subalcalde, a través de estas entidades se descentralizan algunas actividades administrativas e impositivas. Estos macrodistritos son: Centro, Cotahuma, Hampaturi, Mallasa, Max Paredes, Periférica, San Antonio, Sur (subdivida en Calacoto, Obrajes y Ovejuyo), Zongo, los límites corresponde a la gestión 2019. Los Macrodistritos están formados por los distritos. Información obtenida del Gobierno Autónomo Municipal de La Paz en fecha 20 octubre del 2020.

## Ficha técnica

- **Capa original:** `geonode:macrodistrito_gamlp_2019_0f3732dd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_macrodistrito_gamlp_2019_0f3732dd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_macrodistrito_gamlp_2019_0f3732dd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistrito_gamlp_2019_0f3732dd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_macrodistrito_gamlp_2019_0f3732dd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_macrodistrito_gamlp_2019_0f3732dd`).
[^metadata]: Metadatos de geonode:macrodistrito_gamlp_2019_0f3732dd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistrito_gamlp_2019_0f3732dd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_macrodistrito_gamlp_2019_0f3732dd/datapackage.json`).
