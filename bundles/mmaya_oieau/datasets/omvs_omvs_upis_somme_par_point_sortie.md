---
type: "Dataset"
title: "OMVS_UP_Total de quantite d'eau preleve (milliers de m3/an)"
description: "Capa vectorial omvs:omvs_upis_somme_par_point_sortie de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_upis_somme_par_point_sortie"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_upis_somme_par_point_sortie)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_upis_somme_par_point_sortie/metadata.json"
    title: "Metadatos de omvs:omvs_upis_somme_par_point_sortie en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_upis_somme_par_point_sortie/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_UP_Total de quantite d'eau preleve (milliers de m3/an)"
    alt_label:
      - "omvs:omvs_upis_somme_par_point_sortie"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_upis_somme_par_point_sortie"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_upis_somme_par_point_sortie/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6882
      sha256: "b072b6f8e38b046d487b0fa130a01d5f80266937870012683fc069a8c7383cb4"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_upis_somme_par_point_sortie/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25126
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_upis_somme_par_point_sortie/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25798
      sha256: "7e1bddc3b816f74bd7efdcb3b25bd7477a2e8911c2ebadb759606766180ba645"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_upis_somme_par_point_sortie/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_upis_somme_par_point_sortie/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_upis_somme_par_point_sortie/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.37302, 11.05074, -10.08715, 16.64788]
---

# OMVS_UP_Total de quantite d'eau preleve (milliers de m3/an)

Capa vectorial omvs:omvs_upis_somme_par_point_sortie de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:omvs_upis_somme_par_point_sortie`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_upis_somme_par_point_sortie`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_upis_somme_par_point_sortie)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-16.37302, 11.05074, -10.08715, 16.64788]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_upis_somme_par_point_sortie/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_upis_somme_par_point_sortie) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_upis_somme_par_point_sortie`).
[^metadata]: Metadatos de omvs:omvs_upis_somme_par_point_sortie en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_upis_somme_par_point_sortie/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_upis_somme_par_point_sortie/datapackage.json`).
