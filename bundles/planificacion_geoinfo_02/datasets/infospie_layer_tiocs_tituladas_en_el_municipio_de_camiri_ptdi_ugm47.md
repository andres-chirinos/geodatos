---
type: "Dataset"
title: "TIOC's Tituladas en el Municipio de Camiri - PTDI"
description: "El mapa presenta información gráfica de TIOC's tituladas por el INRA en el municipio de Camiri, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_tituladas_en_el_municipio_de_53bbfd5346d7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_tituladas_en_el_municipio_de_53bbfd5346d7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_tituladas_en_el_municipio_de_camiri_ptdi_ugm47/metadata.json"
    title: "Metadatos de infospie:layer_tiocs_tituladas_en_el_municipio_de_camiri__ptdi_ugm47 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_tituladas_en_el_municipio_de_camiri_ptdi_ugm47/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "TIOC's Tituladas en el Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_tiocs_tituladas_en_el_municipio_de_camiri__ptdi_ugm47"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_tituladas_en_el_municipio_de_53bbfd5346d7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_tituladas_en_el_municipio_de_53bbfd5346d7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 324594
      sha256: "59fbcfb390d1ca89ef24c87216f8ad30f0d2b8e9189a42def24234f6dd522557"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_tituladas_en_el_municipio_de_53bbfd5346d7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 708508
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_tituladas_en_el_municipio_de_53bbfd5346d7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77800
      sha256: "b3329efc53374c486a49a8778456530a20d4a914fb2c47f76623cdc8da6f7a00"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_tituladas_en_el_municipio_de_camiri_ptdi_ugm47/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_tituladas_en_el_municipio_de_camiri_ptdi_ugm47/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_tituladas_en_el_municipio_de_camiri_ptdi_ugm47/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.22462, -63.2929, -19.860009]
---

# TIOC's Tituladas en el Municipio de Camiri - PTDI

El mapa presenta información gráfica de TIOC's tituladas por el INRA en el municipio de Camiri, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_tiocs_tituladas_en_el_municipio_de_camiri__ptdi_ugm47`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_tituladas_en_el_municipio_de_53bbfd5346d7`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_tituladas_en_el_municipio_de_53bbfd5346d7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-63.698162, -20.22462, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_tituladas_en_el_municipio_de_camiri_ptdi_ugm47/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_tituladas_en_el_municipio_de_53bbfd5346d7) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_tituladas_en_el_municipio_de_53bbfd5346d7`).
[^metadata]: Metadatos de infospie:layer_tiocs_tituladas_en_el_municipio_de_camiri__ptdi_ugm47 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_tituladas_en_el_municipio_de_camiri_ptdi_ugm47/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_tituladas_en_el_municipio_de_camiri_ptdi_ugm47/datapackage.json`).
