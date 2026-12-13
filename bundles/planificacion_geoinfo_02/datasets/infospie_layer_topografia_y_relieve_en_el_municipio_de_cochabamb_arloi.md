---
type: "Dataset"
title: "Topografía y relieve en el municipio de Cochabamba - PTDI"
description: "El mapa muestra la topografía y el relieve en el municipio de Coochabamba, según el PTDI 2021 - 2025"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_topografia_y_relieve_en_el_municip_8915e14d98dc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_topografia_y_relieve_en_el_municip_8915e14d98dc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi/metadata.json"
    title: "Metadatos de infospie:layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Topografía y relieve en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_topografia_y_relieve_en_el_municip_8915e14d98dc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_topografia_y_relieve_en_el_municip_8915e14d98dc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2562479
      sha256: "252d3d33be637afbf26e0fd814eb5beb2f63379647b04bde259369c3a33956c8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_topografia_y_relieve_en_el_municip_8915e14d98dc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10170819
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_topografia_y_relieve_en_el_municip_8915e14d98dc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2163976
      sha256: "bc439e577728ff8b4bd36e5bbc6818285ec0a2e6d9d743f05cbe3993e89116ba"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.280721, -17.531197, -66.06957, -17.257296]
---

# Topografía y relieve en el municipio de Cochabamba - PTDI

El mapa muestra la topografía y el relieve en el municipio de Coochabamba, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_topografia_y_relieve_en_el_municip_8915e14d98dc`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_topografia_y_relieve_en_el_municip_8915e14d98dc)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-66.280721, -17.531197, -66.06957, -17.257296]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_topografia_y_relieve_en_el_municip_8915e14d98dc) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_topografia_y_relieve_en_el_municip_8915e14d98dc`).
[^metadata]: Metadatos de infospie:layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_topografia_y_relieve_en_el_municipio_de_cochabamb_arloi/datapackage.json`).
