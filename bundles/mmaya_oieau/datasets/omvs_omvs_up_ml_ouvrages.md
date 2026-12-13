---
type: "Dataset"
title: "OMVS_UP_ML_ouvrages"
description: "Capa vectorial omvs:OMVS_UP_ML_ouvrages de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_ml_ouvrages"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_ml_ouvrages)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_ml_ouvrages/metadata.json"
    title: "Metadatos de omvs:OMVS_UP_ML_ouvrages en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_ml_ouvrages/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_UP_ML_ouvrages"
    alt_label:
      - "omvs:OMVS_UP_ML_ouvrages"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_up_ml_ouvrages"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_ml_ouvrages/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 256400
      sha256: "4bbea08e8409b5da6816121ac083069ca2c6da871c4df32655ce4b31d36ee9b3"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_ml_ouvrages/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3256527
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_ml_ouvrages/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117606
      sha256: "b61eb582a049644bf6c1681622cab30e0ae5001c9119f57a66a0b97f0b84f1e2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_ml_ouvrages/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_ml_ouvrages/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_ml_ouvrages/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-12.229444, 12.038056, -6.847222, 15.624444]
---

# OMVS_UP_ML_ouvrages

Capa vectorial omvs:OMVS_UP_ML_ouvrages de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_UP_ML_ouvrages`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_up_ml_ouvrages`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_ml_ouvrages)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3636
- **Extensión WGS84:** `[-12.229444, 12.038056, -6.847222, 15.624444]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_ml_ouvrages/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_ml_ouvrages) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_ml_ouvrages`).
[^metadata]: Metadatos de omvs:OMVS_UP_ML_ouvrages en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_ml_ouvrages/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_ml_ouvrages/datapackage.json`).
