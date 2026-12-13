---
type: "Dataset"
title: "Mancha Urbana del Municipio de Colcapirhua - PTDI"
description: "El mapa muestra la mancha urbana del municipio de Colcapirhua"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_mancha_urbana_del_municipio_de_col_1495ecf4ba9a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_mancha_urbana_del_municipio_de_col_1495ecf4ba9a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mancha_urbana_del_municipio_de_colcapirhua_ptdi_ciqhz/metadata.json"
    title: "Metadatos de infospie:layer_mancha_urbana_del_municipio_de_colcapirhua__ptdi_ciqhz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mancha_urbana_del_municipio_de_colcapirhua_ptdi_ciqhz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mancha Urbana del Municipio de Colcapirhua - PTDI"
    alt_label:
      - "infospie:layer_mancha_urbana_del_municipio_de_colcapirhua__ptdi_ciqhz"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_mancha_urbana_del_municipio_de_col_1495ecf4ba9a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_mancha_urbana_del_municipio_de_col_1495ecf4ba9a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 36856
      sha256: "8a79534d18930baae69be5b80bd6b43a6b9ac87d3197c7134c9b686fb7b98f6f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_mancha_urbana_del_municipio_de_col_1495ecf4ba9a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 145236
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_mancha_urbana_del_municipio_de_col_1495ecf4ba9a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35628
      sha256: "cdf0241a709ee5713d781dd863dda2f2b2ad86a99b51237b2a0d03b2f447da3e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mancha_urbana_del_municipio_de_colcapirhua_ptdi_ciqhz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mancha_urbana_del_municipio_de_colcapirhua_ptdi_ciqhz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mancha_urbana_del_municipio_de_colcapirhua_ptdi_ciqhz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.256398, -17.412563, -66.207379, -17.350099]
---

# Mancha Urbana del Municipio de Colcapirhua - PTDI

El mapa muestra la mancha urbana del municipio de Colcapirhua

## Ficha técnica

- **Capa original:** `infospie:layer_mancha_urbana_del_municipio_de_colcapirhua__ptdi_ciqhz`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_mancha_urbana_del_municipio_de_col_1495ecf4ba9a`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_mancha_urbana_del_municipio_de_col_1495ecf4ba9a)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-66.256398, -17.412563, -66.207379, -17.350099]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mancha_urbana_del_municipio_de_colcapirhua_ptdi_ciqhz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_mancha_urbana_del_municipio_de_col_1495ecf4ba9a) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_mancha_urbana_del_municipio_de_col_1495ecf4ba9a`).
[^metadata]: Metadatos de infospie:layer_mancha_urbana_del_municipio_de_colcapirhua__ptdi_ciqhz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mancha_urbana_del_municipio_de_colcapirhua_ptdi_ciqhz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mancha_urbana_del_municipio_de_colcapirhua_ptdi_ciqhz/datapackage.json`).
