---
type: "Dataset"
title: "Clientes_Domiciliarios"
description: "Capa vectorial geonode:Clientes_Domiciliarios de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios/metadata.json"
    title: "Metadatos de geonode:Clientes_Domiciliarios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Clientes_Domiciliarios"
    alt_label:
      - "geonode:Clientes_Domiciliarios"
      - "geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18740375
      sha256: "eeb095fcf2929c5b2126b4a0f4fcc28518b292b528f4a7d179303da2ba799ac6"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 112658615
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4016552
      sha256: "8837a605026be6909f6081a093a4e860832506f38062276cfa3afe665f3dd447"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.965849, -18.54931, -64.249546, -16.429453]
---

# Clientes_Domiciliarios

Capa vectorial geonode:Clientes_Domiciliarios de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Clientes_Domiciliarios`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 567871
- **Extensión WGS84:** `[-66.965849, -18.54931, -64.249546, -16.429453]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_domiciliarios`).
[^metadata]: Metadatos de geonode:Clientes_Domiciliarios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_domiciliarios/datapackage.json`).
