---
type: "Dataset"
title: "OMVS_SW_BV_OMM"
description: "Capa vectorial omvs:Bassin_OMVS_OMM de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_bassin_omvs_omm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_bassin_omvs_omm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_omvs_omm/metadata.json"
    title: "Metadatos de omvs:Bassin_OMVS_OMM en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_omvs_omm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_BV_OMM"
    alt_label:
      - "omvs:Bassin_OMVS_OMM"
      - "geodatosbolivia_mmaya_oieau_omvs_bassin_omvs_omm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_bassin_omvs_omm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 67758
      sha256: "4b32441c7e99459769da473fbed74a1fe6c0650476161befba668c4a76ff0a8b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_bassin_omvs_omm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 194634
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_bassin_omvs_omm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43228
      sha256: "b0628b95b2c3695916c3c9c1191f5547b6cc8b571f92f400dceb251cfacb590a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_omvs_omm/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_omvs_omm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_omvs_omm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.516667, 10.358333, -6.1625, 18.479167]
---

# OMVS_SW_BV_OMM

Capa vectorial omvs:Bassin_OMVS_OMM de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:Bassin_OMVS_OMM`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_bassin_omvs_omm`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_bassin_omvs_omm)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-16.516667, 10.358333, -6.1625, 18.479167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_omvs_omm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_bassin_omvs_omm) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_bassin_omvs_omm`).
[^metadata]: Metadatos de omvs:Bassin_OMVS_OMM en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_omvs_omm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_bassin_omvs_omm/datapackage.json`).
