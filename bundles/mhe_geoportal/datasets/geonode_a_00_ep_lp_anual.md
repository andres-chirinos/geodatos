---
type: "Dataset"
title: "a__00_EP_LP_Anual"
description: "Capa vectorial geonode:a__00_EP_LP_Anual de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_a_00_ep_lp_anual"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_a_00_ep_lp_anual)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_00_ep_lp_anual/metadata.json"
    title: "Metadatos de geonode:a__00_EP_LP_Anual en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_00_ep_lp_anual/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "a__00_EP_LP_Anual"
    alt_label:
      - "geonode:a__00_EP_LP_Anual"
      - "geodatosbolivia_mhe_geoportal_geonode_a_00_ep_lp_anual"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_a_00_ep_lp_anual/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2375476
      sha256: "87e04cf0ae944de7d27a68b935ccf121b67bba910f6cbf4cc3a4e2b2a9760410"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_a_00_ep_lp_anual/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10879368
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_a_00_ep_lp_anual/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1087827
      sha256: "c354cf4928fff661b8fbc63ac93f67aebc05101c4a5b5fe0d922c45184a4e8c9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_00_ep_lp_anual/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_00_ep_lp_anual/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_00_ep_lp_anual/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.112753, -16.551869, -68.053451, -16.514931]
---

# a__00_EP_LP_Anual

Capa vectorial geonode:a__00_EP_LP_Anual de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:a__00_EP_LP_Anual`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_a_00_ep_lp_anual`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_a_00_ep_lp_anual)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 13729
- **Extensión WGS84:** `[-68.112753, -16.551869, -68.053451, -16.514931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_00_ep_lp_anual/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_a_00_ep_lp_anual) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_a_00_ep_lp_anual`).
[^metadata]: Metadatos de geonode:a__00_EP_LP_Anual en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_00_ep_lp_anual/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_a_00_ep_lp_anual/datapackage.json`).
