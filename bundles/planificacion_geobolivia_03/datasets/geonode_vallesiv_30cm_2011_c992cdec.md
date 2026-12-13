---
type: "Dataset"
title: "Mosaico de fotografias aereas Region Valles IV (2011)"
description: "Cobertura de fotografías aéreas de la región de los valles del Departamento de la Paz, correspondiente a las Provincias Camacho, Muñecas, Omasuyos, Nor Yungas, Sur Yungas, Los Andes, Murillo, Loayza e Inquisivi. Capturadas en el año 2011 por vuelo aerofotogramétrico (Region Valles IV) con una resol…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vallesiv_30cm_2011_c992cdec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vallesiv_30cm_2011_c992cdec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesiv_30cm_2011_c992cdec/metadata.json"
    title: "Metadatos de geonode:vallesiv_30cm_2011_c992cdec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesiv_30cm_2011_c992cdec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico de fotografias aereas Region Valles IV (2011)"
    alt_label:
      - "geonode:vallesiv_30cm_2011_c992cdec"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vallesiv_30cm_2011_c992cdec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vallesiv_30cm_2011_c992cdec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 69224
      sha256: "feeb8778ff7300ae62f859f10af7ead25d7a40c5fdb36acb47f3165a1d2e0bef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vallesiv_30cm_2011_c992cdec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 479854
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vallesiv_30cm_2011_c992cdec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62926
      sha256: "45494cc18114fbb43bda358034d0d4ad7da6fd488764a19bf8239212f9ad0571"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesiv_30cm_2011_c992cdec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesiv_30cm_2011_c992cdec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesiv_30cm_2011_c992cdec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.338659, -17.627226, -66.807689, -15.250122]
---

# Mosaico de fotografias aereas Region Valles IV (2011)

Cobertura de fotografías aéreas de la región de los valles del Departamento de la Paz, correspondiente a las Provincias Camacho, Muñecas, Omasuyos, Nor Yungas, Sur Yungas, Los Andes, Murillo, Loayza e Inquisivi. Capturadas en el año 2011 por vuelo aerofotogramétrico (Region Valles IV) con una resolución espacial de 30 centímetros. Elaborado por el Servicio Nacional de Aerofotogrametría (SNA), única entidad autorizada para realizar este tipo de trabajo aéreo.

## Ficha técnica

- **Capa original:** `geonode:vallesiv_30cm_2011_c992cdec`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vallesiv_30cm_2011_c992cdec`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vallesiv_30cm_2011_c992cdec)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1237
- **Extensión WGS84:** `[-69.338659, -17.627226, -66.807689, -15.250122]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesiv_30cm_2011_c992cdec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vallesiv_30cm_2011_c992cdec) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vallesiv_30cm_2011_c992cdec`).
[^metadata]: Metadatos de geonode:vallesiv_30cm_2011_c992cdec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesiv_30cm_2011_c992cdec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vallesiv_30cm_2011_c992cdec/datapackage.json`).
