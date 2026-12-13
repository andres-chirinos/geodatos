---
type: "Dataset"
title: "OMVS_ENV_Secteurs_forestiers_sensibles"
description: "Capa vectorial omvs:OMVS_ENV_Secteurs_forestiers_sensibles de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_secteurs_forestiers_sensibles"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_secteurs_forestiers_sensibles)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_secteurs_forestiers_sensibles/metadata.json"
    title: "Metadatos de omvs:OMVS_ENV_Secteurs_forestiers_sensibles en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_secteurs_forestiers_sensibles/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_ENV_Secteurs_forestiers_sensibles"
    alt_label:
      - "omvs:OMVS_ENV_Secteurs_forestiers_sensibles"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_env_secteurs_forestiers_sensibles"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_secteurs_forestiers_sensibles/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3859
      sha256: "ef953efe709b76df7cdea72417e839ea201f0ecc2a1fcba86b45252c47234474"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_secteurs_forestiers_sensibles/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2838
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_secteurs_forestiers_sensibles/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20844
      sha256: "bdfa1f537beb61c2dc238e569f64447ca198e6579e2d3ff04f6ed33855bbc97b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_secteurs_forestiers_sensibles/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_secteurs_forestiers_sensibles/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_secteurs_forestiers_sensibles/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-15.321892, 10.124233, -9.467878, 17.220952]
---

# OMVS_ENV_Secteurs_forestiers_sensibles

Capa vectorial omvs:OMVS_ENV_Secteurs_forestiers_sensibles de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_ENV_Secteurs_forestiers_sensibles`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_env_secteurs_forestiers_sensibles`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_secteurs_forestiers_sensibles)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-15.321892, 10.124233, -9.467878, 17.220952]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_secteurs_forestiers_sensibles/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_secteurs_forestiers_sensibles) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_secteurs_forestiers_sensibles`).
[^metadata]: Metadatos de omvs:OMVS_ENV_Secteurs_forestiers_sensibles en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_secteurs_forestiers_sensibles/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_secteurs_forestiers_sensibles/datapackage.json`).
