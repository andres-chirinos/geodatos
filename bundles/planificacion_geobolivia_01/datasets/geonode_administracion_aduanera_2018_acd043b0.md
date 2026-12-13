---
type: "Dataset"
title: "Administraciones Aduaneras, Bolivia (2018)"
description: "Información geoespacial de los 62 puntos de administración aduanera, dentro y fuera del territorio nacional, la Aduana Nacional de Bolivia tiene como objetivo: Controlar el tránsito de las mercaderías de y hacia Bolivia, en aplicación de los regímenes aduaneros generales y especiales, haciendo cump…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_administracion_aduanera_2018_acd043b0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_administracion_aduanera_2018_acd043b0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_administracion_aduanera_2018_acd043b0/metadata.json"
    title: "Metadatos de geonode:administracion_aduanera_2018_acd043b0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_administracion_aduanera_2018_acd043b0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Administraciones Aduaneras, Bolivia (2018)"
    alt_label:
      - "geonode:administracion_aduanera_2018_acd043b0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_administracion_aduanera_2018_acd043b0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_administracion_aduanera_2018_acd043b0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11221
      sha256: "1ec5ea9d8089d30d8643e077e8bab14fa32336fa9bf7b9eb3f881f38daf5e730"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_administracion_aduanera_2018_acd043b0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27680
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_administracion_aduanera_2018_acd043b0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25504
      sha256: "de01611b86ab56813bd72bcf0257100cc0bf28d60e2ed0ccdca269dde302eaf3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_administracion_aduanera_2018_acd043b0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_administracion_aduanera_2018_acd043b0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_administracion_aduanera_2018_acd043b0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.09864, -22.73151, -57.68706, -10.80818]
---

# Administraciones Aduaneras, Bolivia (2018)

Información geoespacial de los 62 puntos de administración aduanera, dentro y fuera del territorio nacional, la Aduana Nacional de Bolivia tiene como objetivo: Controlar el tránsito de las mercaderías de y hacia Bolivia, en aplicación de los regímenes aduaneros generales y especiales, haciendo cumplir la normativa legal y los procedimientos operativos. La función principal es de: Registrar, Coordinar, Controlar y Fiscalizar las operaciones de comercio exterior y tránsito de mercancía que tienen los porteadores internacionales de carga desde y hacia Bolivia. Esta información obtenida de la Aduana Nacional y actualizada a julio 2018.

## Ficha técnica

- **Capa original:** `geonode:administracion_aduanera_2018_acd043b0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_administracion_aduanera_2018_acd043b0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_administracion_aduanera_2018_acd043b0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-72.09864, -22.73151, -57.68706, -10.80818]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_administracion_aduanera_2018_acd043b0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_administracion_aduanera_2018_acd043b0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_administracion_aduanera_2018_acd043b0`).
[^metadata]: Metadatos de geonode:administracion_aduanera_2018_acd043b0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_administracion_aduanera_2018_acd043b0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_administracion_aduanera_2018_acd043b0/datapackage.json`).
