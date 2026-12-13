---
type: "Dataset"
title: "CAF_6_Puntos_PH_RoR"
description: "Capa vectorial geonode:CAF_6_Puntos_PH_RoR de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_6_puntos_ph_ror"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caf_6_puntos_ph_ror)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_6_puntos_ph_ror/metadata.json"
    title: "Metadatos de geonode:CAF_6_Puntos_PH_RoR en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_6_puntos_ph_ror/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CAF_6_Puntos_PH_RoR"
    alt_label:
      - "geonode:CAF_6_Puntos_PH_RoR"
      - "geodatosbolivia_mhe_geoportal_geonode_caf_6_puntos_ph_ror"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_6_puntos_ph_ror/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20091
      sha256: "e257eeda3894c9d52d9d62cb24405229ef21c7c5adc950f59dd4275538be8ba8"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_6_puntos_ph_ror/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87292
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caf_6_puntos_ph_ror/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47171
      sha256: "fa366725b82f9149ee0ed00f8ae706b1ce3c9f063ebb7ab1e64e230a35f562a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_6_puntos_ph_ror/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_6_puntos_ph_ror/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_6_puntos_ph_ror/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.043552, -22.223338, -63.55694, -13.756806]
---

# CAF_6_Puntos_PH_RoR

Capa vectorial geonode:CAF_6_Puntos_PH_RoR de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:CAF_6_Puntos_PH_RoR`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_caf_6_puntos_ph_ror`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_6_puntos_ph_ror)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 147
- **Extensión WGS84:** `[-69.043552, -22.223338, -63.55694, -13.756806]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_6_puntos_ph_ror/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caf_6_puntos_ph_ror) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caf_6_puntos_ph_ror`).
[^metadata]: Metadatos de geonode:CAF_6_Puntos_PH_RoR en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_6_puntos_ph_ror/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caf_6_puntos_ph_ror/datapackage.json`).
