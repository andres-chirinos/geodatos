---
type: "Dataset"
title: "Uso de suelo en el municipio de Cochabamba - PTDI"
description: "El mapa muestra el uso actual del suelo en el Municipio de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_uso_de_suelo_en_el_municipio_de_co_38b9ef3764bb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_uso_de_suelo_en_el_municipio_de_co_38b9ef3764bb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_uso_de_suelo_en_el_municipio_de_cochabamba_ptdi_hfwam/metadata.json"
    title: "Metadatos de infospie:layer_uso_de_suelo_en_el_municipio_de_cochabamba__ptdi_hfwam en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_uso_de_suelo_en_el_municipio_de_cochabamba_ptdi_hfwam/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Uso de suelo en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_uso_de_suelo_en_el_municipio_de_cochabamba__ptdi_hfwam"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_uso_de_suelo_en_el_municipio_de_co_38b9ef3764bb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_uso_de_suelo_en_el_municipio_de_co_38b9ef3764bb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8712741
      sha256: "cbc245ae741eea841071109c682031a368443b7a08b0f285948fbc636ed0aedd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_uso_de_suelo_en_el_municipio_de_co_38b9ef3764bb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26881596
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_uso_de_suelo_en_el_municipio_de_co_38b9ef3764bb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1630178
      sha256: "3c9c94f04f810e436458447d21735f01a6b0e0fdef19ca7a5bd4417dd7db760a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_uso_de_suelo_en_el_municipio_de_cochabamba_ptdi_hfwam/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_uso_de_suelo_en_el_municipio_de_cochabamba_ptdi_hfwam/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_uso_de_suelo_en_el_municipio_de_cochabamba_ptdi_hfwam/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.218771, -17.503043, -66.087041, -17.333398]
---

# Uso de suelo en el municipio de Cochabamba - PTDI

El mapa muestra el uso actual del suelo en el Municipio de Cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_uso_de_suelo_en_el_municipio_de_cochabamba__ptdi_hfwam`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_uso_de_suelo_en_el_municipio_de_co_38b9ef3764bb`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_uso_de_suelo_en_el_municipio_de_co_38b9ef3764bb)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16141
- **Extensión WGS84:** `[-66.218771, -17.503043, -66.087041, -17.333398]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_uso_de_suelo_en_el_municipio_de_cochabamba_ptdi_hfwam/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_uso_de_suelo_en_el_municipio_de_co_38b9ef3764bb) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_uso_de_suelo_en_el_municipio_de_co_38b9ef3764bb`).
[^metadata]: Metadatos de infospie:layer_uso_de_suelo_en_el_municipio_de_cochabamba__ptdi_hfwam en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_uso_de_suelo_en_el_municipio_de_cochabamba_ptdi_hfwam/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_uso_de_suelo_en_el_municipio_de_cochabamba_ptdi_hfwam/datapackage.json`).
