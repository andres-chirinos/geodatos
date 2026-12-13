---
type: "Dataset"
title: "castana_Beni"
description: "Capa vectorial prodAgroPisciFores:castana_beni de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_beni"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_beni)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_beni/metadata.json"
    title: "Metadatos de prodAgroPisciFores:castana_beni en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_beni/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "castana_Beni"
    alt_label:
      - "prodAgroPisciFores:castana_beni"
      - "geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_beni"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_beni/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6664792
      sha256: "95093a7b588df9d1d443c4730d547b79c0701e9c0aa7bf9b99a21b318f016b2e"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_beni/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34266269
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_beni/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5463635
      sha256: "577c781f7cca776dba9e6b7011888ef8c8f7b3e670557938aee8d9101dacbd8c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_beni/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_beni/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_beni/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.49241, -12.000083, -65.020129, -10.387807]
---

# castana_Beni

Capa vectorial prodAgroPisciFores:castana_beni de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `prodAgroPisciFores:castana_beni`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_beni`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_beni)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13043
- **Extensión WGS84:** `[-66.49241, -12.000083, -65.020129, -10.387807]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_beni/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_beni) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_prodagropiscifores_castana_beni`).
[^metadata]: Metadatos de prodAgroPisciFores:castana_beni en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_beni/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/prodagropiscifores_castana_beni/datapackage.json`).
