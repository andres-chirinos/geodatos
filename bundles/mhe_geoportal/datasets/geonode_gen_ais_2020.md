---
type: "Dataset"
title: "Gen_Ais_2020"
description: "Capa vectorial geonode:Gen_Ais_2020 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_ais_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2020/metadata.json"
    title: "Metadatos de geonode:Gen_Ais_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Gen_Ais_2020"
    alt_label:
      - "geonode:Gen_Ais_2020"
      - "geodatosbolivia_mhe_geoportal_geonode_gen_ais_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5292
      sha256: "fff5f9f9a3fff3b0104ea943676a0118ec59b8603991fa618b66e7add84a1136"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12858
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25587
      sha256: "b392378f6c9b6b8e07f08e6abe942df9c54c6bd7c997826a4b8dff5f31c53a47"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2020/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.776998, -22.720919, -57.749263, -10.537381]
---

# Gen_Ais_2020

Capa vectorial geonode:Gen_Ais_2020 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Gen_Ais_2020`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_gen_ais_2020`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2020)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 51
- **Extensión WGS84:** `[-68.776998, -22.720919, -57.749263, -10.537381]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_ais_2020) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_ais_2020`).
[^metadata]: Metadatos de geonode:Gen_Ais_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_ais_2020/datapackage.json`).
