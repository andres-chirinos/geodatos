---
type: "Dataset"
title: "Red Hidrométrica de la Armada Boliviana, 2017"
description: "La cobertura contiene las ubicaciones y características de cada una de las Estaciones de la Red Hidrométrica de la Armada Boliviana, monitoreada por el Servicio Nacional Hidrografía Naval (SNHN), situada en las Unidades Militares Navales; que reportan diariamente los niveles de agua de los cuerpos…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidro_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_hidro_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidro_2017/metadata.json"
    title: "Metadatos de geonode:red_hidro_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidro_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Hidrométrica de la Armada Boliviana, 2017"
    alt_label:
      - "geonode:red_hidro_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_hidro_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidro_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13923
      sha256: "98455051a6eb04f1680e8397f37b4a0d2ae51abd3262418d8b51ea0934d316c5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidro_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34730
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidro_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31620
      sha256: "6a2ac067febd40716a73fc7fb9ddc7655a8153b86023a66409d9aff6edafb959"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidro_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidro_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidro_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.247936, -22.730144, -57.505883, -9.787692]
---

# Red Hidrométrica de la Armada Boliviana, 2017

La cobertura contiene las ubicaciones y características de cada una de las Estaciones de la Red  Hidrométrica de la Armada Boliviana, monitoreada por el Servicio Nacional Hidrografía Naval (SNHN), situada en las Unidades Militares Navales; que reportan diariamente los niveles de agua de los cuerpos de agua navegables para realizar el monitoreo en las tres cuencas Hidrográficas de Bolivia.

## Ficha técnica

- **Capa original:** `geonode:red_hidro_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_hidro_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidro_2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-69.247936, -22.730144, -57.505883, -9.787692]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidro_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_hidro_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidro_2017`).
[^metadata]: Metadatos de geonode:red_hidro_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidro_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidro_2017/datapackage.json`).
