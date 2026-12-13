---
type: "Dataset"
title: "Localización Contenedores de Basura Ciudad de La Paz, Bolivia (2020)"
description: "Información geoespacial de la localización de los contenedores de basura ubicadas en la ciudad de Nuestra Señora de La Paz, distribuidos en los macrodistritos al servicio de la población paceña. Información obtenida del Gobierno Autónomo Municipal de La Paz a noviembre 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_basura_contenedor_lpz_c5924757"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_basura_contenedor_lpz_c5924757)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_basura_contenedor_lpz_c5924757/metadata.json"
    title: "Metadatos de geonode:basura_contenedor_lpz_c5924757 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_basura_contenedor_lpz_c5924757/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Contenedores de Basura Ciudad de La Paz, Bolivia (2020)"
    alt_label:
      - "geonode:basura_contenedor_lpz_c5924757"
      - "geodatosbolivia_planificacion_geobolivia_geonode_basura_contenedor_lpz_c5924757"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_basura_contenedor_lpz_c5924757/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48604
      sha256: "b2576d35c2e1112c342b9e8b97faa54143f2683360439890f9f4709e297eb61b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_basura_contenedor_lpz_c5924757/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 353244
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_basura_contenedor_lpz_c5924757/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39598
      sha256: "b8cf66e331260159bb929bc05cf5ad5bd6827498435fb348d2be3c1dc67de185"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_basura_contenedor_lpz_c5924757/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_basura_contenedor_lpz_c5924757/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_basura_contenedor_lpz_c5924757/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.1647, -16.594578, -68.043248, -16.454516]
---

# Localización Contenedores de Basura Ciudad de La Paz, Bolivia (2020)

Información geoespacial de la localización de los contenedores de basura ubicadas en la ciudad de Nuestra Señora de La Paz, distribuidos en los macrodistritos al servicio de la población paceña. Información obtenida del Gobierno Autónomo Municipal de La Paz a noviembre 2020.

## Ficha técnica

- **Capa original:** `geonode:basura_contenedor_lpz_c5924757`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_basura_contenedor_lpz_c5924757`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_basura_contenedor_lpz_c5924757)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1224
- **Extensión WGS84:** `[-68.1647, -16.594578, -68.043248, -16.454516]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_basura_contenedor_lpz_c5924757/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_basura_contenedor_lpz_c5924757) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_basura_contenedor_lpz_c5924757`).
[^metadata]: Metadatos de geonode:basura_contenedor_lpz_c5924757 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_basura_contenedor_lpz_c5924757/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_basura_contenedor_lpz_c5924757/datapackage.json`).
