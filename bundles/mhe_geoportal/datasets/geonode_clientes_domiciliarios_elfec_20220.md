---
type: "Dataset"
title: "Clientes_Domiciliarios_ELFEC_2022"
description: "Capa vectorial geonode:Clientes_Domiciliarios_ELFEC_20220 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios_elfec_20220"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios_elfec_20220)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios_elfec_20220/metadata.json"
    title: "Metadatos de geonode:Clientes_Domiciliarios_ELFEC_20220 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios_elfec_20220/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Clientes_Domiciliarios_ELFEC_2022"
    alt_label:
      - "geonode:Clientes_Domiciliarios_ELFEC_20220"
      - "geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios_elfec_20220"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios_elfec_20220/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22979084
      sha256: "4d3250cf701bada6332472452cc5beefbfcaa7590931813f791e8bde9e236c76"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios_elfec_20220/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 137205708
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios_elfec_20220/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4324966
      sha256: "e029071fdd546bb9602476fb7b4dbc61a1426ccc5aa3a135b960dda433fcb27d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios_elfec_20220/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios_elfec_20220/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios_elfec_20220/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.965849, -18.54931, -64.249546, -16.429453]
---

# Clientes_Domiciliarios_ELFEC_2022

Capa vectorial geonode:Clientes_Domiciliarios_ELFEC_20220 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Clientes_Domiciliarios_ELFEC_20220`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios_elfec_20220`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios_elfec_20220)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 568527
- **Extensión WGS84:** `[-66.965849, -18.54931, -64.249546, -16.429453]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios_elfec_20220/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios_elfec_20220) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios_elfec_20220`).
[^metadata]: Metadatos de geonode:Clientes_Domiciliarios_ELFEC_20220 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios_elfec_20220/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios_elfec_20220/datapackage.json`).
