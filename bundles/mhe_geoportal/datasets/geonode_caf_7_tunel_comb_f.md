---
type: "Dataset"
title: "CAF_7_Tunel_COMB_F"
description: "Capa vectorial geonode:CAF_7_Tunel_COMB_F de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_7_tunel_comb_f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caf_7_tunel_comb_f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_7_tunel_comb_f/metadata.json"
    title: "Metadatos de geonode:CAF_7_Tunel_COMB_F en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_7_tunel_comb_f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CAF_7_Tunel_COMB_F"
    alt_label:
      - "geonode:CAF_7_Tunel_COMB_F"
      - "geodatosbolivia_mhe_geoportal_geonode_caf_7_tunel_comb_f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_7_tunel_comb_f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6688
      sha256: "6be66c04e057abdd8f0075925b3b3b35034f6226e4f74a2d64f211dbcf07283e"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_7_tunel_comb_f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10456
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_7_tunel_comb_f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23417
      sha256: "4ff24288b3666a5f7de9aabfc6d7d1400d48a221d99506d83bde7dad859246d7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_7_tunel_comb_f/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_7_tunel_comb_f/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_7_tunel_comb_f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.700139, -22.139306, -64.289037, -14.10547]
---

# CAF_7_Tunel_COMB_F

Capa vectorial geonode:CAF_7_Tunel_COMB_F de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:CAF_7_Tunel_COMB_F`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_caf_7_tunel_comb_f`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_7_tunel_comb_f)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-68.700139, -22.139306, -64.289037, -14.10547]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_7_tunel_comb_f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caf_7_tunel_comb_f) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_7_tunel_comb_f`).
[^metadata]: Metadatos de geonode:CAF_7_Tunel_COMB_F en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_7_tunel_comb_f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_7_tunel_comb_f/datapackage.json`).
